from pathlib import Path
import shutil
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
SITE = REPO / "site"
env = Environment(loader=FileSystemLoader(ROOT), autoescape=select_autoescape(["html"]))

for name in ["index", "states"]:
    (ROOT / f"{name}.html").write_text(
        env.get_template(f"pages/{name}.html").render(), encoding="utf-8"
    )

SITE.mkdir(exist_ok=True)
for name in ["index.html", "states.html"]:
    shutil.copy2(ROOT / name, SITE / name)

site_static = SITE / "static"
if site_static.exists():
    shutil.rmtree(site_static)
shutil.copytree(ROOT / "static", site_static)
(SITE / ".nojekyll").touch()
print("Build complete: handoff/ and site/ have been updated.")
