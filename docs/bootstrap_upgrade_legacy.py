"""Run using the existing installed Python when old upgrade is trust-gated.

No company kit, checkout, operator credential, enrollment or OAuth restart.
Release discovery/verification executes the already installed trusted code.
Only verified wheel bytes may execute in the short-lived helper environment.
"""

from __future__ import annotations
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from prisma_common.installed_binding import runtime_directory
from prisma_common.trusted_binding import public_key_fingerprint
from prisma_user.release_channel import _latest_signed_release, _run_gh


def upgrade(workspace: Path, *, runner=_run_gh, profile_update: Path | None = None):
    system = "windows" if os.name == "nt" else "macos"
    _, runtime = runtime_directory(workspace, platform=system)
    key = runtime / "release-publisher.raw"
    if key.is_symlink() or not key.is_file() or key.stat().st_size != 32:
        raise ValueError(
            "Retained publisher pin is unavailable; stop without changing trust"
        )
    fingerprint = public_key_fingerprint(key.read_bytes())
    with _latest_signed_release(fingerprint, system, runner) as (
        release,
        verified_fingerprint,
        version,
    ):
        if verified_fingerprint != fingerprint:
            raise ValueError("Publisher changed")
        with TemporaryDirectory(prefix="prisma-signed-upgrade-") as temporary:
            import sys

            subprocess.run(
                [sys.executable, "-m", "venv", temporary], check=True, timeout=120
            )
            python = Path(temporary) / (
                "Scripts/python.exe" if os.name == "nt" else "bin/python"
            )
            subprocess.run(
                [
                    str(python),
                    "-m",
                    "pip",
                    "install",
                    "--no-index",
                    "--disable-pip-version-check",
                    "--find-links",
                    str(release / "wheels"),
                    f"pancracio-prisma-user=={version}",
                ],
                check=True,
                timeout=180,
            )
            subprocess.run(
                [
                    str(python),
                    "-m",
                    "prisma_user.cli",
                    "upgrade",
                    "--workspace",
                    str(workspace),
                    "--release",
                    str(release),
                    "--trusted-publisher-fingerprint",
                    fingerprint,
                    *(
                        ["--profile-update", str(profile_update)]
                        if profile_update is not None
                        else []
                    ),
                ],
                check=True,
                timeout=600,
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--profile-update", type=Path)
    args = parser.parse_args()
    upgrade(args.workspace.absolute(), profile_update=args.profile_update)
