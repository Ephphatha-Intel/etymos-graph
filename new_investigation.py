import os, sys
slug, title = sys.argv[1], sys.argv[2]
d = f"content/investigations/{slug}"
os.makedirs(d, exist_ok=True)
open(f"{d}/index.md", "w").write(f"---\ntitle: {title}\ntags:\n  - investigation/{slug}\n---\n# {title}\n\n## Key Entities & Cross-Case Bridges\n- \n")
idx = open("content/index.md").read().replace("## Canonical Cross-Case Entity Bridges", f"- **[[investigations/{slug}/index|{title}]]**\n\n## Canonical Cross-Case Entity Bridges")
open("content/index.md", "w").write(idx)
print(f"Scaffolded {d}/index.md and registered in content/index.md")
