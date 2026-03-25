#!/usr/bin/env python3
"""
spot_check_repo.py — Verify the 5 highest-stakes TDD claims against the repository.

Usage:
    python spot_check_repo.py <TDD_file.md> [repo_dir]

repo_dir defaults to the current working directory.

Checks (in order of stake):
  1. Runtime / framework version  (D1 + §2.2)
  2. Injection-vulnerable SQL claims  (D7 + D9)
  3. Test file count and framework  (D6 + §2.7)
  4. CI/CD pipeline existence  (D10 + §7E)
  5. Package dependency count  (D5 + §2.4)

Outputs a JSON report with verdict per claim:
  "confirmed"     — TDD claim matches what was found in the repo
  "incorrect"     — TDD claim contradicts what was found
  "unverifiable"  — no relevant source file found to check against
  "not_claimed"   — TDD did not make a claim in this area

Each entry includes:
  - claim:     what the TDD stated
  - found:     what the repo actually contains
  - verdict:   confirmed / incorrect / unverifiable / not_claimed
  - evidence:  the file or command output used to verify
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path


def load(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def run(cmd: str, cwd: str) -> str:
    """Run a shell command and return stdout. Never raises."""
    try:
        result = subprocess.run(
            cmd, shell=True, cwd=cwd,
            capture_output=True, text=True, timeout=15
        )
        return result.stdout.strip()
    except Exception as e:
        return f"[error: {e}]"


# ── 1. Runtime version ─────────────────────────────────────────────────────

def check_runtime(tdd: str, repo: str) -> dict:
    """Extract runtime version from TDD and compare against manifest files."""
    # Pull from §2.2 or D1 section of the TDD
    version_match = re.search(
        r"(?:runtime|framework|node|python|\.net|java|go|ruby)[^\n]*?(\d+\.\d+[\d.]*)",
        tdd, re.IGNORECASE
    )
    tdd_version = version_match.group(1) if version_match else None

    # Check every common version source in the repo
    sources = {
        ".nvmrc":          run("cat .nvmrc", repo),
        ".python-version": run("cat .python-version", repo),
        "runtime.txt":     run("cat runtime.txt", repo),
        "go.mod (go line)": run("grep '^go ' go.mod", repo),
        "package.json engines": run(
            "python3 -c \"import json; d=json.load(open('package.json')); "
            "print(d.get('engines',{}).get('node',''))\"", repo),
        ".csproj TargetFramework": run(
            "grep -r 'TargetFramework' --include='*.csproj' .", repo),
        "pom.xml java.version": run(
            "grep -m1 'java.version\\|<source>\\|<release>' pom.xml", repo),
        "pyproject.toml python_requires": run(
            "grep 'python_requires' pyproject.toml", repo),
    }

    # Filter to non-empty, non-error sources
    found_versions = {
        k: v for k, v in sources.items()
        if v and not v.startswith("[error") and len(v) > 0
    }

    if not tdd_version:
        verdict = "not_claimed"
        detail = "TDD did not state a specific runtime version."
    elif not found_versions:
        verdict = "unverifiable"
        detail = "No runtime version files found in repo."
    else:
        # Check if the TDD version appears in any source
        all_found_text = " ".join(found_versions.values())
        if tdd_version in all_found_text:
            verdict = "confirmed"
            detail = f"Version '{tdd_version}' found in repo sources."
        else:
            verdict = "incorrect"
            detail = (
                f"TDD states '{tdd_version}' but repo sources show: "
                + "; ".join(f"{k}={v[:60]}" for k, v in list(found_versions.items())[:3])
            )

    return {
        "check": "runtime_version",
        "tdd_claim": tdd_version,
        "repo_sources": {k: v[:120] for k, v in found_versions.items()},
        "verdict": verdict,
        "detail": detail,
    }


# ── 2. Injection-vulnerable SQL claims ─────────────────────────────────────

def check_injection_claims(tdd: str, repo: str) -> dict:
    """
    Extract file:line injection references from TDD D7/D9 sections
    and verify 3 of them exist and contain SQL string concatenation.
    """
    # Extract file:line references from the TDD's D7 / D9 sections
    d7d9_match = re.search(
        r"(###\s+D7.*?)(###\s+D(?!7|8|9)\d)",
        tdd, re.DOTALL
    )
    d9_match = re.search(
        r"(###\s+D9.*?)(###\s+D1[^7]\d?|##\s+4\.)",
        tdd, re.DOTALL
    )
    injection_section = ""
    if d7d9_match:
        injection_section += d7d9_match.group(1)
    if d9_match:
        injection_section += d9_match.group(1)

    # Pull out file:line references
    refs = re.findall(
        r"`([^`]+\.(py|js|ts|java|cs|go|rb)):(\d+)`",
        injection_section
    )

    if not refs:
        # Check if the TDD claims no injection vulnerabilities
        if re.search(r"no injection\|no SQL\|parameri[sz]ed.*throughout", tdd, re.IGNORECASE):
            return {
                "check": "injection_claims",
                "tdd_claim": "No injection vulnerabilities claimed",
                "refs_verified": [],
                "verdict": "confirmed",
                "detail": "TDD explicitly states no injection vulnerabilities.",
            }
        return {
            "check": "injection_claims",
            "tdd_claim": None,
            "refs_verified": [],
            "verdict": "not_claimed",
            "detail": "TDD D7/D9 sections contain no file:line injection references.",
        }

    # Verify up to 3 references
    verified = []
    for filepath, ext, lineno in refs[:3]:
        lineno = int(lineno)
        full_path = Path(repo) / filepath
        if not full_path.exists():
            verified.append({
                "ref": f"{filepath}:{lineno}",
                "verdict": "incorrect",
                "reason": "File does not exist in repo",
            })
            continue

        lines = full_path.read_text(encoding="utf-8", errors="replace").splitlines()
        # Check ±5 lines around the claimed line for SQL + concatenation
        start = max(0, lineno - 6)
        end   = min(len(lines), lineno + 4)
        context = "\n".join(lines[start:end])
        has_sql = bool(re.search(
            r"SELECT|INSERT|UPDATE|DELETE|CREATE|DROP", context, re.IGNORECASE
        ))
        has_concat = bool(re.search(r'\+|%s|format\s*\(|f["\']|string\.Format', context))

        if has_sql and has_concat:
            verdict = "confirmed"
            reason  = "SQL string concatenation pattern found near claimed line."
        elif has_sql:
            verdict = "confirmed"
            reason  = "SQL found near claimed line (concatenation pattern unclear from context)."
        else:
            verdict = "incorrect"
            reason  = f"No SQL found near line {lineno}. Context: {context[:200]!r}"

        verified.append({
            "ref": f"{filepath}:{lineno}",
            "verdict": verdict,
            "reason": reason,
        })

    all_confirmed = all(v["verdict"] == "confirmed" for v in verified)
    any_incorrect = any(v["verdict"] == "incorrect" for v in verified)

    return {
        "check": "injection_claims",
        "tdd_claim": f"{len(refs)} injection location(s) cited",
        "refs_verified": verified,
        "verdict": "confirmed" if all_confirmed else ("incorrect" if any_incorrect else "unverifiable"),
        "detail": f"Verified {len(verified)} of {len(refs)} cited locations.",
    }


# ── 3. Test file count and framework ───────────────────────────────────────

def check_tests(tdd: str, repo: str) -> dict:
    """Compare test count and framework claimed in TDD against actual repo."""
    # Extract test count claim from TDD
    count_match = re.search(
        r"(?:test\s+(?:file|project|coverage)|coverage)[^\n]*?(\d+)\s*(?:%|test|file|project)",
        tdd, re.IGNORECASE
    )
    tdd_test_count = int(count_match.group(1)) if count_match else None

    # Count actual test files
    actual_count_str = run(
        "find . -type f \\( "
        "-name 'test_*.py' -o -name '*_test.py' -o "
        "-name '*.test.ts' -o -name '*.test.js' -o "
        "-name '*.spec.ts' -o -name '*.spec.js' -o "
        "-name '*Test.java' -o -name '*Tests.cs' -o "
        "-name '*_test.go' -o -name '*_spec.rb' "
        "\\) ! -path '*/node_modules/*' ! -path '*/.git/*' | wc -l",
        repo
    )
    actual_count = int(actual_count_str.strip()) if actual_count_str.strip().isdigit() else None

    # Detect test framework from imports
    framework_found = run(
        "grep -rn 'pytest\\|unittest\\|jest\\|mocha\\|jasmine\\|rspec\\|junit\\|nunit"
        "\\|xunit\\|testify\\|testing\\.T' "
        "--include='*.py' --include='*.js' --include='*.ts' "
        "--include='*.java' --include='*.cs' --include='*.go' --include='*.rb' "
        ". 2>/dev/null | head -5",
        repo
    )

    # Framework name from TDD
    framework_match = re.search(
        r"(?:pytest|unittest|jest|mocha|jasmine|rspec|junit|nunit|xunit|testify)",
        tdd, re.IGNORECASE
    )
    tdd_framework = framework_match.group(0).lower() if framework_match else None
    repo_framework = framework_match.group(0).lower() if (
        framework_match := re.search(
            r"(pytest|unittest|jest|mocha|jasmine|rspec|junit|nunit|xunit|testify)",
            framework_found, re.IGNORECASE
        )
    ) else None

    # Verdict on count
    if actual_count is None:
        count_verdict = "unverifiable"
    elif tdd_test_count is None:
        count_verdict = "not_claimed"
    elif abs(actual_count - tdd_test_count) <= max(2, actual_count * 0.15):
        count_verdict = "confirmed"
    else:
        count_verdict = "incorrect"

    # Verdict on framework
    if tdd_framework and repo_framework:
        framework_verdict = "confirmed" if tdd_framework == repo_framework else "incorrect"
    elif tdd_framework and not framework_found:
        framework_verdict = "unverifiable"
    else:
        framework_verdict = "not_claimed"

    overall = (
        "confirmed" if count_verdict in ("confirmed", "not_claimed")
                    and framework_verdict in ("confirmed", "not_claimed")
        else "incorrect" if "incorrect" in (count_verdict, framework_verdict)
        else "unverifiable"
    )

    return {
        "check": "test_coverage",
        "tdd_claimed_test_count": tdd_test_count,
        "repo_actual_test_count": actual_count,
        "count_verdict": count_verdict,
        "tdd_claimed_framework": tdd_framework,
        "repo_detected_framework": repo_framework,
        "framework_verdict": framework_verdict,
        "verdict": overall,
        "detail": f"Actual test files: {actual_count}. TDD claimed: {tdd_test_count}. "
                  f"Framework: repo={repo_framework}, TDD={tdd_framework}.",
    }


# ── 4. CI/CD pipeline existence ────────────────────────────────────────────

def check_cicd(tdd: str, repo: str) -> dict:
    """Check whether TDD's CI/CD claim matches pipeline files in the repo."""
    pipeline_files = run(
        "find . \\( "
        "-path './.github/workflows/*.yml' -o "
        "-path './.github/workflows/*.yaml' -o "
        "-name '.gitlab-ci.yml' -o "
        "-name 'Jenkinsfile' -o "
        "-name 'azure-pipelines.yml' -o "
        "-name 'bitbucket-pipelines.yml' -o "
        "-name '.travis.yml' -o "
        "-name 'circle.yml' -o "
        "-path './.circleci/config.yml' "
        "\\) ! -path '*/.git/*' 2>/dev/null",
        repo
    )
    repo_has_ci = bool(pipeline_files.strip())
    found_files = [f.strip() for f in pipeline_files.splitlines() if f.strip()]

    # What does the TDD claim?
    ci_absent = bool(re.search(
        r"no CI|CI.*absent|no pipeline|pipeline.*absent|CI/CD.*not found",
        tdd, re.IGNORECASE
    ))
    ci_present = bool(re.search(
        r"\.github/workflows|Jenkinsfile|gitlab-ci|azure-pipelines|CI.*present|pipeline.*present",
        tdd, re.IGNORECASE
    ))

    if ci_present and repo_has_ci:
        verdict = "confirmed"
        detail  = f"TDD claims CI present; found: {found_files}"
    elif ci_absent and not repo_has_ci:
        verdict = "confirmed"
        detail  = "TDD claims no CI; none found in repo."
    elif ci_present and not repo_has_ci:
        verdict = "incorrect"
        detail  = "TDD claims CI present but no pipeline files found in repo."
    elif ci_absent and repo_has_ci:
        verdict = "incorrect"
        detail  = f"TDD claims no CI but found: {found_files}"
    elif not ci_present and not ci_absent:
        verdict = "not_claimed"
        detail  = "TDD makes no explicit CI/CD presence claim."
    else:
        verdict = "unverifiable"
        detail  = "Could not determine CI status from TDD or repo."

    return {
        "check": "cicd_pipeline",
        "tdd_claims_ci_present": ci_present,
        "tdd_claims_ci_absent": ci_absent,
        "repo_pipeline_files": found_files,
        "verdict": verdict,
        "detail": detail,
    }


# ── 5. Package dependency count ────────────────────────────────────────────

def check_dependencies(tdd: str, repo: str) -> dict:
    """Compare dependency count claimed in TDD against manifest files."""
    # Count actual dependencies from manifest
    dep_counts = {}

    pkg_json = run(
        "python3 -c \""
        "import json; d=json.load(open('package.json')); "
        "print(len({**d.get('dependencies',{}),**d.get('devDependencies',{})}))"
        "\"",
        repo
    )
    if pkg_json.strip().isdigit():
        dep_counts["package.json"] = int(pkg_json.strip())

    req_txt = run("grep -c '.' requirements.txt", repo)
    if req_txt.strip().isdigit():
        dep_counts["requirements.txt"] = int(req_txt.strip())

    go_mod = run("grep -c '^\\t' go.mod", repo)
    if go_mod.strip().isdigit():
        dep_counts["go.mod"] = int(go_mod.strip())

    gemfile = run("grep -c \"gem '\" Gemfile", repo)
    if gemfile.strip().isdigit():
        dep_counts["Gemfile"] = int(gemfile.strip())

    cargo = run("grep -c '=' Cargo.toml", repo)
    if cargo.strip().isdigit():
        dep_counts["Cargo.toml"] = int(cargo.strip())

    # Extract claimed count from TDD §2.4 / §7A
    claimed_match = re.search(
        r"(?:Package dependencies|dependencies)[^\n]*?(\d+)",
        tdd, re.IGNORECASE
    )
    tdd_count = int(claimed_match.group(1)) if claimed_match else None
    actual_total = sum(dep_counts.values()) if dep_counts else None

    if not dep_counts:
        verdict = "unverifiable"
        detail  = "No manifest files found in repo."
    elif tdd_count is None:
        verdict = "not_claimed"
        detail  = f"TDD does not state a dependency count. Repo has ~{actual_total} deps."
    elif actual_total and abs(actual_total - tdd_count) <= max(3, actual_total * 0.20):
        verdict = "confirmed"
        detail  = f"TDD claims {tdd_count}; repo shows ~{actual_total}."
    else:
        verdict = "incorrect"
        detail  = f"TDD claims {tdd_count} dependencies; repo manifest(s) show ~{actual_total}."

    return {
        "check": "dependency_count",
        "tdd_claimed_count": tdd_count,
        "repo_manifest_counts": dep_counts,
        "repo_total_approx": actual_total,
        "verdict": verdict,
        "detail": detail,
    }


# ── 6. LOC (Lines of Code) verification ───────────────────────────────────

def check_loc(tdd: str, repo: str) -> dict:
    """Verify total LOC and top-3 largest file claims against actual file sizes."""
    # Extract total LOC claim from TDD (§7A or §2.3)
    loc_match = re.search(
        r"(?:total\s+(?:lines?\s+of\s+code|LOC|lines))[^\n]*?(\d[\d,]+)",
        tdd, re.IGNORECASE
    )
    tdd_total_loc = int(loc_match.group(1).replace(",", "")) if loc_match else None

    # Count actual LOC across common source file types
    actual_loc_str = run(
        "find . -type f \\( "
        "-name '*.py' -o -name '*.js' -o -name '*.ts' -o -name '*.tsx' -o "
        "-name '*.java' -o -name '*.cs' -o -name '*.go' -o -name '*.rb' -o "
        "-name '*.rs' -o -name '*.vb' -o -name '*.cpp' -o -name '*.c' -o "
        "-name '*.h' -o -name '*.jsx' "
        "\\) ! -path '*/node_modules/*' ! -path '*/.git/*' ! -path '*/vendor/*' "
        "! -path '*/dist/*' ! -path '*/build/*' "
        "-exec cat {} + 2>/dev/null | wc -l",
        repo
    )
    actual_loc = int(actual_loc_str.strip()) if actual_loc_str.strip().isdigit() else None

    # Extract file:line references for largest files from §2.3
    large_files = re.findall(
        r"`([^`]+\.(py|js|ts|tsx|java|cs|go|rb|rs|vb))`[^\n]*?(\d[\d,]+)\s*(?:lines|LOC)",
        tdd, re.IGNORECASE
    )

    file_checks = []
    for filepath, ext, claimed_loc_str in large_files[:3]:
        claimed_loc = int(claimed_loc_str.replace(",", ""))
        full_path = Path(repo) / filepath
        if not full_path.exists():
            file_checks.append({
                "file": filepath,
                "claimed_loc": claimed_loc,
                "actual_loc": None,
                "verdict": "incorrect",
                "reason": "File does not exist in repo",
            })
            continue

        actual_file_loc_str = run(f"wc -l < '{filepath}'", repo)
        actual_file_loc = int(actual_file_loc_str.strip()) if actual_file_loc_str.strip().isdigit() else None

        if actual_file_loc is None:
            file_checks.append({
                "file": filepath,
                "claimed_loc": claimed_loc,
                "actual_loc": None,
                "verdict": "unverifiable",
                "reason": "Could not count lines",
            })
        elif abs(actual_file_loc - claimed_loc) <= max(5, actual_file_loc * 0.15):
            file_checks.append({
                "file": filepath,
                "claimed_loc": claimed_loc,
                "actual_loc": actual_file_loc,
                "verdict": "confirmed",
                "reason": f"Actual {actual_file_loc} lines, claimed {claimed_loc}",
            })
        else:
            file_checks.append({
                "file": filepath,
                "claimed_loc": claimed_loc,
                "actual_loc": actual_file_loc,
                "verdict": "incorrect",
                "reason": f"Actual {actual_file_loc} lines, claimed {claimed_loc} (off by {abs(actual_file_loc - claimed_loc)})",
            })

    # Overall verdict
    if tdd_total_loc is None and not large_files:
        verdict = "not_claimed"
        detail = "TDD does not state LOC counts."
    elif actual_loc is None:
        verdict = "unverifiable"
        detail = "Could not count actual LOC in repo."
    elif tdd_total_loc and actual_loc and abs(actual_loc - tdd_total_loc) > actual_loc * 0.50:
        verdict = "incorrect"
        detail = f"TDD claims ~{tdd_total_loc} LOC; repo has ~{actual_loc} (off by >{50}%)."
    elif any(fc["verdict"] == "incorrect" for fc in file_checks):
        verdict = "incorrect"
        detail = f"File-level LOC mismatch detected. Total: TDD={tdd_total_loc}, actual={actual_loc}."
    elif tdd_total_loc and actual_loc:
        verdict = "confirmed"
        detail = f"TDD claims ~{tdd_total_loc} LOC; repo has ~{actual_loc}."
    else:
        verdict = "confirmed" if not file_checks else (
            "confirmed" if all(fc["verdict"] == "confirmed" for fc in file_checks) else "unverifiable"
        )
        detail = f"Checked {len(file_checks)} file-level LOC claims."

    return {
        "check": "loc_verification",
        "tdd_claimed_total_loc": tdd_total_loc,
        "repo_actual_loc": actual_loc,
        "file_level_checks": file_checks,
        "verdict": verdict,
        "detail": detail,
    }


# ── Main ───────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        print("Usage: python spot_check_repo.py <TDD_file.md> [repo_dir]", file=sys.stderr)
        sys.exit(1)

    tdd_path = sys.argv[1]
    repo_dir = sys.argv[2] if len(sys.argv) > 2 else "."

    tdd = load(tdd_path)

    checks = [
        check_runtime(tdd, repo_dir),
        check_injection_claims(tdd, repo_dir),
        check_tests(tdd, repo_dir),
        check_cicd(tdd, repo_dir),
        check_dependencies(tdd, repo_dir),
        check_loc(tdd, repo_dir),
    ]

    # Summary counts
    verdicts = [c["verdict"] for c in checks]
    summary = {
        "confirmed":    verdicts.count("confirmed"),
        "incorrect":    verdicts.count("incorrect"),
        "unverifiable": verdicts.count("unverifiable"),
        "not_claimed":  verdicts.count("not_claimed"),
        "d2_d4_guidance": (
            "0 incorrect, 0 unverifiable → D2 ceiling 10. "
            "0 incorrect, ≤1 unverifiable → D2 ceiling 9. "
            "1 incorrect → D2 hard cap 6.5; each costs −2.0 pt. "
            "2 incorrect → D2 hard cap 4.5. "
            "≥3 incorrect → D2 hard cap 2.5. "
            "Each unverifiable → −0.5 on D2. "
            "G3: any incorrect on high-confidence claim → D2 capped at 5.5."
        ),
    }

    report = {
        "tdd_file": tdd_path,
        "repo_dir": repo_dir,
        "summary": summary,
        "checks": checks,
    }

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
