"""Install Claude Code Game Studios into the Rikenas Vakt Unreal project.

Copies the studio's .claude/ folder, the Unreal engine reference and this
kit's project.yaml, CLAUDE.md and workstream guide into RikenasVakt_UE.

Usage (from the fork checkout, Python 3.8+):
    python rikenas-vakt/install_rv.py <path to RikenasVakt_UE> [--dry-run] [--force]

Without --force it stops if the target already has .claude/, CLAUDE.md or
project.yaml. With --force those are first moved to
<target>/_ccgs_backup_<timestamp>/. Hold the Unreal lock while it runs.
"""
import argparse
import datetime
import json
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
REPO = KIT.parent
SKIP = shutil.ignore_patterns("agent-memory", "worktrees", "settings.local.json", "__pycache__")


def source_commit():
    try:
        return subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"


def plan(target):
    """Return (src, dst) pairs to copy; directories end up as whole trees."""
    return [
        (REPO / ".claude", target / ".claude"),
        (REPO / "docs" / "engine-reference" / "unreal", target / "docs" / "engine-reference" / "unreal"),
        (REPO / "docs" / "engine-reference" / "README.md", target / "docs" / "engine-reference" / "README.md"),
        (KIT / "project.yaml", target / "project.yaml"),
        (KIT / "CLAUDE.md", target / "CLAUDE.md"),
        (KIT / "ARBETSSTROMMAR.md", target / ".claude" / "docs" / "rikenas-vakt-arbetsstrommar.md"),
    ]


def rv_settings(path):
    """Drop permissions.defaultMode so the session's own mode (the integrator's) wins."""
    data = json.loads(path.read_text(encoding="utf-8"))
    data.get("permissions", {}).pop("defaultMode", None)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", type=Path, help="RikenasVakt_UE folder (holds RikenasVaktUE.uproject)")
    ap.add_argument("--dry-run", action="store_true", help="list what would be copied, change nothing")
    ap.add_argument("--force", action="store_true", help="back up and replace an existing install")
    args = ap.parse_args()

    target = args.target.resolve()
    if not (target / "RikenasVaktUE.uproject").is_file():
        sys.exit(f"Stopp: {target} har ingen RikenasVaktUE.uproject.")

    existing = [p for p in (target / ".claude", target / "CLAUDE.md", target / "project.yaml") if p.exists()]
    if existing and not args.force:
        sys.exit("Stopp: finns redan: " + ", ".join(str(p) for p in existing) + ". Kör med --force för att säkerhetskopiera och ersätta.")

    steps = plan(target)
    for src, dst in steps:
        if not src.exists():
            sys.exit(f"Stopp: källan saknas: {src}")
        print(f"{'(prov) ' if args.dry_run else ''}{src.relative_to(REPO)} -> {dst}")
    if args.dry_run:
        return

    if existing:
        backup = target / f"_ccgs_backup_{datetime.datetime.now():%Y%m%d_%H%M%S}"
        backup.mkdir()
        for p in existing:
            shutil.move(str(p), str(backup / p.name))
        print(f"Säkerhetskopia: {backup}")

    for src, dst in steps:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dst, ignore=SKIP, dirs_exist_ok=True)
        else:
            shutil.copy2(src, dst)

    rv_settings(target / ".claude" / "settings.json")
    (target / ".claude" / "RIKENAS_VAKT_INSTALL.txt").write_text(
        f"Claude Code Game Studios installed {datetime.datetime.now():%Y-%m-%d %H:%M}\n"
        f"from western183/claude-code-game-studios @ {source_commit()} (rikenas-vakt kit)\n",
        encoding="utf-8")
    print("Klart. Starta Claude Code i RikenasVakt_UE och kör /project-settings för att se inställningarna.")


if __name__ == "__main__":
    main()
