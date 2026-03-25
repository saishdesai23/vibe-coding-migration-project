#!/usr/bin/env python3
"""
check_tdd.py — Mechanical completeness and scoring verification for a populated TDD.

Usage:
    python check_tdd.py <TDD_file.md>

Outputs a JSON report covering:
  - sections:       which top-level sections are present / missing
  - dimensions:     which D1–D17 blocks are present / missing
  - subsections:    which §2.1–§2.8 and §7A–§7E sub-sections are present / missing
  - placeholders:   count and locations of unfilled template placeholders
  - scoring:        Priority Score formula verification for all 17 dimensions
  - d1_signals:     evidence-thinness signals for D1 (Input Coverage) scoring
  - d3_signals:     structural signals for D3 (Template Adherence) scoring

D1 and D3 scores can be directly derived from this report's outputs.
"""

import json
import re
import sys
from pathlib import Path


# ── Section presence patterns ──────────────────────────────────────────────

TOP_SECTIONS = [
    "Executive Summary",
    "Repository Overview",
    "Master Scoring Matrix",
    "Top 10 Findings",
    "Remediation Roadmap",
    "Appendix",
]

DIMENSIONS = [f"D{i}" for i in range(1, 18)]

SUBSECTIONS_S2 = {
    "2.1": "Solution Structure",
    "2.2": "Target Runtime",
    "2.3": "Lines of Code",
    "2.4": "Package",
    "2.5": "Database Access",
    "2.6": "Configuration Files",
    "2.7": "Test Projects",
    "2.8": "Code Quality Tooling",
}

SUBSECTIONS_S7 = {
    "7A": "Raw Metrics",
    "7B": "File Inventory",
    "7C": "Inaccessible Files",
    "7D": "Database Schema",
    "7E": "CI/CD Pipeline",
}

# Patterns that indicate an unfilled placeholder
PLACEHOLDER_PATTERNS = [
    r"\[ \]",                        # empty scoring cell
    r"\[Overall summary",            # dimension summary not written
    r"\[file:line\]",                # evidence not filled
    r"\[e\.g\.,",                    # example not replaced
    r"\[Action description\]",       # roadmap action not filled
    r"\[One-sentence description\]", # Top 10 finding not filled
    r"\[Write 4",                    # executive summary not filled
    r"\[System Name\]",              # header not filled
    r"\[repository-name\]",          # header not filled
    r"\[YYYY-MM-DD\]",               # date not filled
    r"\[Name / AI Agent\]",          # analyst not filled
    r"\[ summary \]",                # scoring matrix summary not filled
    r"\[list D#\]",                  # score distribution not filled
    r"\[ list ",                     # generic list placeholder
    r"\[N\]",                        # numeric placeholder not filled
]

# Signals that a dimension section is generic / thinly populated
GENERIC_SIGNALS = [
    r"present or absent\.",                    # phrase from template, not filled
    r"yes/no, and which frameworks",           # from template
    r"or absence where the runtime",           # from template
    r"\[Positive findings, if any\]",          # from template
    r"Assesses.*\. Looks for",                 # just repeating the dimension definition
    r"could be improved",                      # vague recommendation
    r"should be considered",                   # vague recommendation
    r"various modules",                        # non-specific location
    r"several places",                         # non-specific location
    r"some files",                             # non-specific location
    r"across the codebase",                    # non-specific scope
    r"throughout the application",             # non-specific scope
    r"in multiple locations",                  # non-specific location
    r"best practices suggest",                 # filler, not evidence
    r"industry standard",                      # filler, not evidence
    r"generally follows",                      # vague assessment
    r"no significant issues",                  # non-specific positive
    r"appears to be",                          # hedging without evidence
    r"seems to",                               # hedging without evidence
    r"\[TODO\]",                               # unfilled marker
    r"\[TBD\]",                                # unfilled marker
]


def load(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def check_sections(text: str) -> dict:
    results = {}
    for s in TOP_SECTIONS:
        results[s] = s in text
    return results


def check_dimensions(text: str) -> dict:
    results = {}
    for d in DIMENSIONS:
        # Match "### D1:" or "### D1 —" or "### D1."
        pattern = rf"###\s+{d}[\s:\.–—]"
        results[d] = bool(re.search(pattern, text))
    return results


def check_subsections(text: str) -> dict:
    results = {}
    for key, label in {**SUBSECTIONS_S2, **SUBSECTIONS_S7}.items():
        results[key] = label in text
    return results


def check_placeholders(text: str) -> dict:
    hits = []
    for pattern in PLACEHOLDER_PATTERNS:
        for m in re.finditer(pattern, text):
            line_num = text[:m.start()].count("\n") + 1
            hits.append({
                "line": line_num,
                "pattern": pattern,
                "snippet": text[max(0, m.start()-30):m.end()+30].replace("\n", " ").strip(),
            })
    return {
        "count": len(hits),
        "locations": hits[:40],  # cap at 40 for readability
    }


def extract_scoring_tables(text: str) -> list[dict]:
    """
    Extract Severity, Effort, Frequency of Change, Blast Radius, and Priority Score
    from each dimension's scoring table.
    Returns a list of dicts, one per dimension found.
    """
    results = []
    # Split on dimension headings
    dim_blocks = re.split(r"(###\s+D\d{1,2}[\s:\.–—])", text)

    i = 1
    while i < len(dim_blocks) - 1:
        heading = dim_blocks[i].strip()
        body = dim_blocks[i + 1]
        dim_id = re.search(r"D(\d{1,2})", heading)
        if not dim_id:
            i += 2
            continue
        dim_num = int(dim_id.group(1))

        def extract_metric(label: str, block: str) -> str | None:
            pattern = rf"\|\s*{re.escape(label)}\s*\|\s*`?([^`|\n]+)`?\s*\|"
            m = re.search(pattern, block)
            if m:
                val = m.group(1).strip().strip("`").strip()
                return val if val not in ("[ ]", "", " ") else None
            return None

        severity    = extract_metric("Severity", body)
        effort      = extract_metric("Effort", body)
        frequency   = extract_metric("Frequency of Change", body)
        blast       = extract_metric("Blast Radius", body)
        priority    = extract_metric("\\*\\*Priority Score\\*\\*", body)

        # Try to parse numeric values
        def to_num(v: str | None) -> float | None:
            if v is None:
                return None
            m = re.search(r"[\d.]+", v)
            return float(m.group()) if m else None

        sev_n  = to_num(severity)
        freq_n = to_num(frequency)
        blast_n = to_num(blast)
        pri_n  = to_num(priority)

        # Verify formula: Priority = (Severity × 2) + Blast Radius + Frequency
        formula_ok = None
        expected = None
        if sev_n is not None and freq_n is not None and blast_n is not None:
            expected = (sev_n * 2) + blast_n + freq_n
            if pri_n is not None:
                formula_ok = abs(pri_n - expected) < 0.1
            else:
                formula_ok = False  # priority missing despite components being filled

        results.append({
            "dimension": f"D{dim_num}",
            "severity": severity,
            "effort": effort,
            "frequency": frequency,
            "blast_radius": blast,
            "priority_score": priority,
            "expected_priority": round(expected, 1) if expected is not None else None,
            "formula_ok": formula_ok,
            "all_filled": all(v is not None for v in [severity, effort, frequency, blast, priority]),
        })
        i += 2

    return results


def check_d1_signals(text: str, dim_results: dict) -> dict:
    """
    Signals that feed directly into the D1 (Input Coverage) score.
    """
    missing_dims = [d for d, present in dim_results.items() if not present]
    generic_count = sum(
        1 for pattern in GENERIC_SIGNALS
        if re.search(pattern, text)
    )
    # Count evidence bullets across all dimension sections
    evidence_bullets = len(re.findall(r"^- `[^`]+`:", text, re.MULTILINE))
    file_line_refs = len(re.findall(r"`[^`]+\.(py|js|ts|java|cs|go|rb|rs):\d+`", text))

    return {
        "missing_dimensions": missing_dims,
        "missing_dimension_count": len(missing_dims),
        "generic_template_phrases_found": generic_count,
        "evidence_bullets_with_file_ref": evidence_bullets,
        "file_line_references": file_line_refs,
        "note": (
            "missing_dimensions > 0 → severe D1 penalty. "
            "generic_template_phrases_found > 3 → dimensions not properly filled. "
            "file_line_references < 10 → thin evidence across the board."
        ),
    }


def check_d3_signals(text: str, section_results: dict, dim_results: dict,
                     subsection_results: dict, placeholder_results: dict) -> dict:
    """
    Signals that feed directly into the D3 (Template Adherence) score.
    """
    missing_sections   = [s for s, ok in section_results.items() if not ok]
    missing_dims       = [d for d, ok in dim_results.items() if not ok]
    missing_subsections = [k for k, ok in subsection_results.items() if not ok]
    placeholder_count  = placeholder_results["count"]

    # Check Top 10 Findings table has 10 rows
    top10_rows = len(re.findall(r"^\|\s*\d+\s*\|", text, re.MULTILINE))

    # Check Roadmap has all 3 horizons
    horizons = {
        "Horizon 1": "Horizon 1" in text,
        "Horizon 2": "Horizon 2" in text,
        "Horizon 3": "Horizon 3" in text,
    }

    # Check Master Scoring Matrix has 17 rows
    matrix_rows = len(re.findall(r"^\|\s*\d{1,2}\s*\|\s*\w", text, re.MULTILINE))

    return {
        "missing_top_level_sections": missing_sections,
        "missing_dimensions": missing_dims,
        "missing_subsections": missing_subsections,
        "unfilled_placeholder_count": placeholder_count,
        "top10_rows_found": min(top10_rows, 10),  # cap; matrix rows also match this pattern
        "horizon_presence": horizons,
        "scoring_matrix_rows_found": matrix_rows,
        "note": (
            "placeholder_count 0 → full marks eligible. "
            "missing_dimensions > 0 → large D3 penalty. "
            "top10_rows_found < 10 → §5 incomplete. "
            "scoring_matrix_rows_found < 17 → §4 incomplete."
        ),
    }


def derive_score_guidance(d1: dict, d3: dict, scoring: list) -> dict:
    """
    Translate the mechanical counts into indicative score bands for D1 and D3.
    These are starting points; Claude applies final judgment.
    """
    # D1 guidance — exact ceilings, no ranges
    missing_d = d1["missing_dimension_count"]
    generic   = d1["generic_template_phrases_found"]
    file_refs = d1["file_line_references"]
    if missing_d == 0 and generic == 0 and file_refs >= 25:
        d1_band = "10"
    elif missing_d == 0 and generic <= 1 and file_refs >= 20:
        d1_band = "9"
    elif missing_d <= 1 and generic <= 2 and file_refs >= 15:
        d1_band = "8"
    elif missing_d <= 2 and generic <= 3 and file_refs >= 10:
        d1_band = "7"
    elif missing_d <= 4 and generic <= 6:
        d1_band = "5"
    elif missing_d <= 8:
        d1_band = "3"
    else:
        d1_band = "1"

    # D3 guidance — exact ceilings, no ranges
    missing_ph = d3["unfilled_placeholder_count"]
    missing_s  = len(d3["missing_top_level_sections"])
    missing_dd = len(d3["missing_dimensions"])
    horizons   = d3.get("horizon_presence", {})
    all_horizons = all(horizons.values()) if horizons else False
    if missing_ph == 0 and missing_s == 0 and missing_dd == 0 and all_horizons:
        d3_band = "10"
    elif missing_ph == 0 and missing_s == 0 and missing_dd == 0:
        d3_band = "9"
    elif missing_ph <= 2 and missing_s == 0 and missing_dd == 0:
        d3_band = "8"
    elif missing_ph <= 5 and missing_s == 0 and missing_dd == 0:
        d3_band = "7"
    elif missing_ph <= 10 or missing_dd <= 1:
        d3_band = "5"
    elif missing_ph <= 20 or missing_dd <= 4:
        d3_band = "3"
    else:
        d3_band = "1"

    # Scoring formula errors
    formula_errors = [s for s in scoring if s["formula_ok"] is False]
    all_filled     = [s for s in scoring if not s["all_filled"]]

    return {
        "D1_indicative_band": d1_band,
        "D3_indicative_band": d3_band,
        "priority_score_formula_errors": [
            {
                "dimension": e["dimension"],
                "severity": e["severity"],
                "frequency": e["frequency"],
                "blast_radius": e["blast_radius"],
                "stated_priority": e["priority_score"],
                "expected_priority": e["expected_priority"],
            }
            for e in formula_errors
        ],
        "dimensions_with_incomplete_scoring_table": [s["dimension"] for s in all_filled],
        "note": (
            "D1/D3 bands are hard ceilings — apply mandatory deductions mechanically. "
            "priority_score_formula_errors → each error reduces D2 and D5 scores (double jeopardy). "
            "generic_template_phrases_found → each reduces D1 by 0.5 pt."
        ),
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python check_tdd.py <TDD_file.md>", file=sys.stderr)
        sys.exit(1)

    path = sys.argv[1]
    text = load(path)

    sections    = check_sections(text)
    dimensions  = check_dimensions(text)
    subsections = check_subsections(text)
    placeholders = check_placeholders(text)
    scoring     = extract_scoring_tables(text)
    d1_signals  = check_d1_signals(text, dimensions)
    d3_signals  = check_d3_signals(text, sections, dimensions, subsections, placeholders)
    guidance    = derive_score_guidance(d1_signals, d3_signals, scoring)

    report = {
        "file": path,
        "sections": sections,
        "dimensions": dimensions,
        "subsections": subsections,
        "placeholders": placeholders,
        "scoring_tables": scoring,
        "d1_signals": d1_signals,
        "d3_signals": d3_signals,
        "score_guidance": guidance,
    }

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
