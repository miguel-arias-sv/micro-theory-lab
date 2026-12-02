"""Export every app in apps/ as a static Shinylive app into <site>/apps/<name>/.

Each app is staged with a copy of the microlab package and apps/_common.py, so the browser
runs exactly the code that the tests check. Run after `quarto render`:

    python tools/build_apps.py            # all apps into _site/apps
    python tools/build_apps.py 04-slutsky # one app
"""

from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
APPS = ROOT / "apps"
STAGE = ROOT / "_apps_build"
SITE = ROOT / "_site"


def stage(name: str) -> Path:
    src = APPS / name
    dst = STAGE / name
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    shutil.copy2(src / "app.py", dst / "app.py")
    shutil.copy2(APPS / "_common.py", dst / "_common.py")
    shutil.copytree(ROOT / "src" / "microlab", dst / "microlab", ignore=shutil.ignore_patterns("__pycache__"))
    # Shinylive only scans the app's top-level files for imports, so declare what microlab needs.
    (dst / "requirements.txt").write_text("\n".join(["numpy", "scipy", "matplotlib"]) + "\n", encoding="utf-8")
    return dst


def shinylive_cli() -> str:
    """The shinylive command that belongs to this Python (it has no `python -m shinylive`)."""
    for cand in (Path(sys.executable).parent / "shinylive", Path(sys.executable).parent / "shinylive.exe"):
        if cand.exists():
            return str(cand)
    found = shutil.which("shinylive")
    if not found:
        sys.exit("shinylive not found: pip install shinylive")
    return found


def main(names=None):
    names = names or sorted(p.name for p in APPS.iterdir() if p.is_dir() and (p / "app.py").exists())
    out = SITE / "apps"
    out.mkdir(parents=True, exist_ok=True)
    for name in names:
        staged = stage(name)
        cmd = [shinylive_cli(), "export", str(staged), str(out), "--subdir", name]
        print("exporting", name, flush=True)
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    shutil.rmtree(STAGE, ignore_errors=True)
    print(f"{len(names)} apps in {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
