import os, re, shutil, zipfile

GCHP_DIR = "content/investigations/gchp"
ENT_DIR = "content/entities"
with zipfile.ZipFile(os.path.expanduser("~/Desktop/GCHP/GCHP_QUARTZ_GRAPH.zip")) as zf:
    zf.extractall(GCHP_DIR)

def add_tag(txt, tag):
    if re.search(r"^tags:\s*$", txt, re.M):
        return re.sub(r"^tags:\s*\n", f"tags:\n  - {tag}\n", txt, count=1, flags=re.M)
    if re.search(r"^tags:\s*\[", txt, re.M):
        return re.sub(r"^tags:\s*\[", f"tags: [{tag}, ", txt, count=1, flags=re.M)
    if txt.startswith("---\n"):
        return re.sub(r"^---\n", f"---\ntags:\n  - {tag}\n", txt, count=1)
    return f"---\ntags:\n  - {tag}\n---\n\n" + txt

for rd, _, fls in os.walk(GCHP_DIR):
    for fn in fls:
        if fn.endswith(".md"):
            p = os.path.join(rd, fn)
            open(p, "w", encoding="utf-8").write(add_tag(open(p, encoding="utf-8").read(), "investigation/gchp"))

# Promote matching GCHP nodes to content/entities/ (avoids duplicate filenames) or create new bridges
existing = {fn.lower(): os.path.join(GCHP_DIR, fn) for fn in os.listdir(GCHP_DIR) if fn.endswith(".md")}
bridges = {
    "John_Horhn.md": ("horhn", "# MS State Sen. John Horhn\n- **Role:** Board Member (GCHP) & MS State Senator (District 26)\n- **Investigations:** [[investigations/gchp/index|Case 01: GCHP Audit]]\n"),
    "Ashton_J_Ryan_Jr.md": ("ryan", "# Ashton J. Ryan, Jr.\n- **Role:** Former CEO/Chairman, First NBC Bank (`CIK 0001496631`) & GCHP Director (`GCHP-EV-0046`–`0049`)\n- **Investigations:** [[investigations/gchp/index|Case 01: GCHP Audit]]\n"),
    "Willie_Gable_Jr.md": ("gable", "# Rev. Willie Gable, Jr.\n- **Role:** GCHP Director & McCaleb Educational Fund, Inc. (`$40.51M` TY24 subsidiary flows)\n- **Investigations:** [[investigations/gchp/index|Case 01: GCHP Audit]]\n"),
    "1626_Oretha_Castle_Haley_Blvd.md": ("1626", "# 1626 Oretha Castle Haley Blvd (New Orleans, LA)\n- **Role:** Shared Registered Hub (`GCHP Inc.`, `GCHP-Management LLC`, `GCHP-Scott LLC`, `McKee City Living LP`, `Virginia Meadows LLCs`)\n- **Investigations:** [[investigations/gchp/index|Case 01: GCHP Audit]]\n")
}
linked = []
for target_fn, (kw, fallback) in bridges.items():
    hit = next((path for k, path in existing.items() if kw in k), None)
    if hit:
        dest = os.path.join(ENT_DIR, os.path.basename(hit))
        shutil.move(hit, dest)
        open(dest, "w", encoding="utf-8").write(add_tag(open(dest, encoding="utf-8").read(), "canonical-entity"))
        linked.append(f"[[{os.path.splitext(os.path.basename(dest))[0]}]]")
    else:
        dest = os.path.join(ENT_DIR, target_fn)
        open(dest, "w", encoding="utf-8").write(add_tag(fallback, "canonical-entity"))
        linked.append(f"[[{os.path.splitext(target_fn)[0]}]]")

master = f"""---
title: Etymos Intelligence Graph — Master Index
tags:
  - master-hub
---

# Etymos Cross-Investigation Knowledge Graph

Interactive network mapping institutional interlocks, federal pass-throughs, corporate registries, and public-records audits.

## Active Investigations
- **[[investigations/gchp/index|Case 01: Gulf Coast Housing Partnership (`EIN 20-4216595`)]]** — `$138.66M` federal inflows, `$1.00M` Hinds County ARPA SLFRF, `GCHP-Management LLC` (`+$10.33M`), `58` multi-state parcels (`$38.66M`), and First NBC Bank interlocks (`49` authenticated Bates exhibits).

## Canonical Cross-Case Entity Bridges
- {' | '.join(linked)}
"""
open("content/index.md", "w", encoding="utf-8").write(master)
print("Imported GCHP graph & promoted canonical bridges:", ", ".join(linked))
