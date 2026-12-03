import csv, hashlib, os, re, shutil

GCHP_OUT = os.path.expanduser("~/Desktop/GCHP/COURT_READY_FILE")
NLM_DIR = os.path.expanduser("~/Desktop/GCHP/NLM_SOURCES")
Q_CASE = "content/investigations/gchp"
os.makedirs(NLM_DIR, exist_ok=True)

def link_bridges(txt):
    rules = [
        (r"\bJohn Horhn\b", "[[john-horhn|John Horhn]]"),
        (r"\bAshton J\. Ryan, Jr\.", "[[ashton-j-ryan-jr|Ashton J. Ryan, Jr.]]"),
        (r"\bWillie Gable, Jr\.", "[[reverend-willie-gable-jr|Rev. Willie Gable, Jr.]]"),
        (r"1626 Oretha Castle Haley Blvd\.?", "[[1626-oretha-castle-haley-blvd|1626 Oretha Castle Haley Blvd]]"),
    ]
    for pat, rep in rules:
        txt = re.sub(pat, rep, txt)
    return txt

chapters = [
    ("02_FORENSIC_CASE_FILE.md", "01-forensic-case-file.md", "01. Forensic Case File & Core Findings"),
    ("06_CHRONOLOGICAL_EVIDENCE_TIMELINE.md", "02-chronological-timeline.md", "02. Chronological Evidence Timeline (2006–2025)"),
    ("15_FIRST_NBC_INTERLOCK_EXHIBIT.md", "03-first-nbc-interlock.md", "03. First NBC Bank & Ashton J. Ryan, Jr. Interlock"),
    ("10_REGULATORY_REFERRAL_BRIEF.md", "04-regulatory-brief.md", "04. Statutory & Regulatory Referral Brief"),
]

for src_fn, dst_fn, title in chapters:
    body = open(os.path.join(GCHP_OUT, src_fn), encoding="utf-8").read()
    q_doc = f"---\ntitle: \"{title}\"\ntags:\n  - investigation/gchp\n  - case-narrative\n---\n\n{link_bridges(body)}"
    open(os.path.join(Q_CASE, dst_fn), "w", encoding="utf-8").write(q_doc)
    shutil.copyfile(os.path.join(GCHP_OUT, src_fn), os.path.join(NLM_DIR, src_fn))

# Convert key CSV schedules into Markdown tables for both Quartz & NotebookLM
for csv_fn, md_fn, title in [
    ("00_EVIDENCE_INDEX_FRE902.csv", "05-bates-evidence-index.md", "05. Master Bates Evidence Index (GCHP-EV-0001–0049)"),
    ("16_MULTI_STATE_PARCEL_EXHIBIT.csv", "06-multi-state-parcels.md", "06. Multi-State Property Portfolio (58 Parcels / $38.66M)"),
    ("09_DISREGARDED_ENTITY_ROLLUP_AUDIT.csv", "07-disregarded-entities-audit.md", "07. Disregarded Entity Rollup Audit (39 LLCs)"),
]:
    rows = list(csv.reader(open(os.path.join(GCHP_OUT, csv_fn), encoding="utf-8")))
    md_tbl = [f"# {title}", "", "| " + " | ".join(rows[0]) + " |", "| " + " | ".join(["---"]*len(rows[0])) + " |"]
    md_tbl += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    tbl_txt = "\n".join(md_tbl) + "\n"
    open(os.path.join(Q_CASE, md_fn), "w", encoding="utf-8").write(f"---\ntitle: \"{title}\"\ntags:\n  - investigation/gchp\n---\n\n{tbl_txt}")
    open(os.path.join(NLM_DIR, md_fn), "w", encoding="utf-8").write(tbl_txt)

case_hub = """---
title: "Case 01: Gulf Coast Housing Partnership (EIN 20-4216595)"
tags:
  - investigation/gchp
---

# Case 01: Gulf Coast Housing Partnership (`EIN 20-4216595`)

## Sectioned Investigative Dossier
- **[[01-forensic-case-file|01. Forensic Case File & Core Findings]]** — `$138.66M` federal inflows, `$1.00M` Hinds County ARPA SLFRF, and `GCHP-Management LLC` (`+$10.33M`).
- **[[02-chronological-timeline|02. Chronological Evidence Timeline (2006–2025)]]** — Bates-cited sequence (`GCHP-EV-0001`–`0049`).
- **[[03-first-nbc-interlock|03. First NBC Bank & Ashton J. Ryan, Jr. Interlock]]** — SEC `10-K`/`DEF 14A` dual-board disclosures and `FNBC MLK Investments LLC`.
- **[[04-regulatory-brief|04. Statutory & Regulatory Referral Brief]]** — `IRC §§ 6033, 4958` and `2 CFR § 200` compliance analysis.
- **[[05-bates-evidence-index|05. Master Bates Evidence Index]]** — All 49 SHA-256 authenticated primary sources.
- **[[06-multi-state-parcels|06. Multi-State Property Portfolio]]** — 58 parcels (`$38.66M` total valuation across MS, AL, and TX).
- **[[07-disregarded-entities-audit|07. Disregarded Entity Rollup Audit]]** — TY 2022–2024 balance-sheet trajectories across 39 LLCs.

## Cross-Case Canonical Entity Bridges
- [[john-horhn]] | [[ashton-j-ryan-jr]] | [[reverend-willie-gable-jr]] | [[1626-oretha-castle-haley-blvd]]
"""
open(os.path.join(Q_CASE, "index.md"), "w", encoding="utf-8").write(case_hub)

zpath = os.path.expanduser("~/Desktop/GCHP/GCHP_COURT_PRODUCTION_PACKAGE.zip")
print("Sealed ZIP SHA-256:", hashlib.sha256(open(zpath, "rb").read()).hexdigest())
print("NLM files ready in:", NLM_DIR, "| Count:", len(os.listdir(NLM_DIR)))
