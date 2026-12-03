import os, re, shutil

GCHP = "content/investigations/gchp"
QN = os.path.join(GCHP, "quartz_notes")
ENT = "content/entities"

# 1. Flatten quartz_notes/ up into content/investigations/gchp/
if os.path.isdir(QN):
    for fn in os.listdir(QN):
        shutil.move(os.path.join(QN, fn), os.path.join(GCHP, fn))
    os.rmdir(QN)

# 2. Promote real GCHP nodes into content/entities/ (removing disconnected stubs)
for old in ("John_Horhn.md", "Willie_Gable_Jr.md", "Ashton_J_Ryan_Jr.md", "1626_Oretha_Castle_Haley_Blvd.md"):
    p = os.path.join(ENT, old)
    if os.path.exists(p): os.remove(p)

for slug in ("john-horhn.md", "reverend-willie-gable-jr.md"):
    src, dst = os.path.join(GCHP, slug), os.path.join(ENT, slug)
    if os.path.exists(src):
        txt = re.sub(r"^tags:\s*\n", "tags:\n  - canonical-entity\n", open(src, encoding="utf-8").read(), count=1, flags=re.M)
        open(dst, "w", encoding="utf-8").write(txt)
        os.remove(src)

open(f"{ENT}/ashton-j-ryan-jr.md", "w", encoding="utf-8").write("---\ntitle: Ashton J. Ryan, Jr.\ntags:\n  - canonical-entity\n---\n# Ashton J. Ryan, Jr.\n- Former CEO/Chairman, First NBC Bank (`CIK 0001496631`) & GCHP Director (`GCHP-EV-0046`–`0049`).\n- **Cases:** [[investigations/gchp/index|Case 01: GCHP Audit]]\n")
open(f"{ENT}/1626-oretha-castle-haley-blvd.md", "w", encoding="utf-8").write("---\ntitle: 1626 Oretha Castle Haley Blvd\ntags:\n  - canonical-entity\n---\n# 1626 Oretha Castle Haley Blvd (New Orleans, LA)\n- Shared registered hub (`GCHP Inc.`, `GCHP-Management LLC`, `GCHP-Scott LLC`, `McKee City Living LP`, `Virginia Meadows LLCs`).\n- **Cases:** [[investigations/gchp/index|Case 01: GCHP Audit]]\n")

idx = open("content/index.md", encoding="utf-8").read()
idx = re.sub(r"## Canonical Cross-Case Entity Bridges[\s\S]*$", "## Canonical Cross-Case Entity Bridges\n- [[john-horhn]] | [[ashton-j-ryan-jr]] | [[reverend-willie-gable-jr]] | [[1626-oretha-castle-haley-blvd]]\n", idx)
open("content/index.md", "w", encoding="utf-8").write(idx)

# 3. Create reusable CLI generator for future investigations
cli = '''import os, sys
slug, title = sys.argv[1], sys.argv[2]
d = f"content/investigations/{slug}"
os.makedirs(d, exist_ok=True)
open(f"{d}/index.md", "w").write(f"---\\ntitle: {title}\\ntags:\\n  - investigation/{slug}\\n---\\n# {title}\\n\\n## Key Entities & Cross-Case Bridges\\n- \\n")
idx = open("content/index.md").read().replace("## Canonical Cross-Case Entity Bridges", f"- **[[investigations/{slug}/index|{title}]]**\\n\\n## Canonical Cross-Case Entity Bridges")
open("content/index.md", "w").write(idx)
print(f"Scaffolded {d}/index.md and registered in content/index.md")
'''
open("new_investigation.py", "w", encoding="utf-8").write(cli)
print("Unified canonical entity bridges & created new_investigation.py")
