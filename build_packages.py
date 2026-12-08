#!/usr/bin/env python3
"""Rebuild the openHAB TOS 7 Docker package (dual-arch) deterministically.

Standalone rebuild of the submitted package, trimmed from the packaging
pipeline: renders the 4 package files from src/openhab/ and packs
dist/openhab/<platform>/openhab-fe2131art.tar.gz plus its .sha256
sidecar, for x86_64 and aarch64. The tar is built deterministically
(fixed mtime/uid/gid, sorted names, gzip mtime 0), so rebuilding the
same sources reproduces the submitted sha256 exactly:

  x86_64  ae556adbd5923334d41fd03f4d2c0c2de033d80dec6a18b2060464e491861a4a
  aarch64 1ed20dd0bfcfb33bed88f97aeb347f67af295d37a6e196298eba0184f7db6fc0

Usage:
  python3 build_packages.py [--publisher "Developer Name"]
The publisher MUST match the developer name registered on
https://developer.terra-master.com.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import shutil
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "src" / "openhab"
DIST = HERE / "dist" / "openhab"
PLATFORMS = ("x86_64", "aarch64")

APP_ID = "openhab-fe2131art"
VERSION = "5.2.5"
HOST_PORT = 18122
HELP_URL = "https://www.openhab.org/docs/installation/docker.html"
OFFICIAL_URL = "https://www.openhab.org/"


def config_ini(publisher: str, platform: str) -> str:
    cfg = {
        "id": APP_ID,
        "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": publisher,
        "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True,
        "open_path": True,
        "resize": True,
        "maxmin": True,
        "width": 0,
        "height": 0,
        "help": HELP_URL,
        "version": VERSION,
        "beta": False,
        "low_version": "TOS7.0",
        "category": ["Utilities"],
        "depend": ["DockerEngine"],
        "relation": ["docker", "DockerEngine"],
        "platform": platform,
        "official": OFFICIAL_URL,
        "application_type": "docker",
        "system_id": "",
        "package": "",
        "compose_project": APP_ID,
        "user": APP_ID,
        "allow_open_in_mobile": False,
    }
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"


def render_files(publisher: str, platform: str) -> dict:
    lang_text = (SRC / "openhab.lang").read_text(encoding="utf-8")
    lang_text = lang_text.replace("__PUBLISHER__", publisher)
    assert "__PUBLISHER__" not in lang_text
    compose_text = (SRC / "docker-compose.yml").read_text(encoding="utf-8")
    compose_text = compose_text.replace("__APP_ID__", APP_ID)
    assert "__APP_ID__" not in compose_text
    icon_text = (SRC / "openhab.svg").read_text(encoding="utf-8")
    return {
        "config.ini": config_ini(publisher, platform),
        f"{APP_ID}.lang": lang_text,
        f"{APP_ID}.svg": icon_text,
        "docker-compose.yml": compose_text,
    }


def write_tar(tar_path: Path, files: dict) -> None:
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw,
                           mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name].encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""
                    info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))


def build(publisher: str) -> None:
    for platform in PLATFORMS:
        files = render_files(publisher, platform)
        plat_dir = DIST / platform
        if plat_dir.exists():
            shutil.rmtree(plat_dir)
        stage = plat_dir / "unpacked"
        stage.mkdir(parents=True)
        for name in ("config.ini", f"{APP_ID}.lang", f"{APP_ID}.svg",
                     "docker-compose.yml"):
            with open(stage / name, "w", encoding="utf-8",
                      newline="\n") as fh:
                fh.write(files[name])
        tar_path = plat_dir / f"{APP_ID}.tar.gz"
        write_tar(tar_path, files)
        digest = hashlib.sha256(tar_path.read_bytes()).hexdigest()
        (plat_dir / f"{APP_ID}.tar.gz.sha256").write_text(
            f"{digest}  {APP_ID}.tar.gz\n", encoding="utf-8")
        print(f"openhab {platform}: {tar_path}  sha256={digest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--publisher", default="fe2131-art",
                        help="developer name as registered on the TOS "
                             "Developer Platform")
    args = parser.parse_args()
    build(args.publisher)
