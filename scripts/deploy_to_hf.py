"""Publish the verified production build to the existing RoboNav Space."""
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
README = ROOT / "deployment" / "README.md"


def prepare_build():
    # Fail early if the build is incomplete; never publish a broken folder.
    required = [
        DIST / "index.html",
        DIST / "engine-worker.js",
        DIST / "python" / "robonav.py",
        DIST / "pyodide" / "pyodide.js",
        DIST / "pyodide" / "pyodide.asm.wasm",
        DIST / "pyodide" / "python_stdlib.zip",
    ]
    for file in required:
        if not file.is_file() or file.stat().st_size == 0:
            raise RuntimeError(f"Missing build file: {file.relative_to(ROOT)}")
    if not any((DIST / "assets").glob("*.js")):
        raise RuntimeError("Missing compiled React JavaScript assets.")
    # The Space serves the prebuilt website directly, not the Vite source.
    shutil.copy2(README, DIST / "README.md")


def main():
    prepare_build()
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError(
            "HF_TOKEN is missing. Add it in GitHub Settings > Secrets and variables > Actions."
        )

    # Upload only the compiled site to the existing Space. The GitHub
    # repository remains the sole source for future code changes.
    from huggingface_hub import HfApi

    repo_id = os.environ.get("HF_SPACE_ID", "RoboNav/RoboNav-Website")
    commit = os.environ.get("GITHUB_SHA", "manual")[:12]
    HfApi(token=token).upload_folder(
        repo_id=repo_id,
        repo_type="space",
        folder_path=str(DIST),
        # Remove obsolete hashed frontend assets only. Keep all other
        # existing Space files and the Space's Git history intact.
        delete_patterns=["assets/*"],
        commit_message=f"Deploy RoboNav Project ({commit})",
    )
    print(f"Published to https://huggingface.co/spaces/{repo_id}")


if __name__ == "__main__":
    main()
