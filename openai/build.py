#!/usr/bin/env python3
"""Build the OpenAI plugin ZIP in both package formats from one source.

The Codex manifest (midespensa/.codex-plugin/plugin.json) and .mcp.json are
the source. This writes the portable Agent Plugins files next to them
(plugin.json and mcp.json at the plugin root) and zips the plugin folder's
contents at the ZIP root, as OpenAI's submission docs ask:
https://developers.openai.com/plugins/deploy/submission

Usage: python3 openai/build.py
"""

import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
PLUGIN = ROOT / "midespensa"
DIST = ROOT.parent / "dist" / "midespensa-openai.zip"
REPOSITORY = "https://github.com/elminson/midespensa-claude-plugin"


def read(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: pathlib.Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def portable_manifest(codex: dict) -> dict:
    """The Agent Plugins manifest: listing fields move under extensions.com.openai.interface."""
    openai = codex.get("extensions", {}).get("com.openai", {})

    return {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": codex["name"],
        "version": codex["version"],
        "description": codex["description"],
        "author": codex["author"],
        "homepage": codex["homepage"],
        "repository": REPOSITORY,
        "license": codex["license"],
        "keywords": ["meal plan", "groceries", "recipes", "dominican republic", "prices"],
        "extensions": {"com.openai": {"interface": codex["interface"], **openai}},
    }


def portable_mcp(codex_mcp: dict) -> dict:
    return {"$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", **codex_mcp}


def build() -> None:
    codex = read(PLUGIN / ".codex-plugin" / "plugin.json")
    write(PLUGIN / "plugin.json", portable_manifest(codex))
    write(PLUGIN / "mcp.json", portable_mcp(read(PLUGIN / ".mcp.json")))

    DIST.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(DIST, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(PLUGIN.rglob("*")):
            if path.is_file() and path.name != ".DS_Store":
                archive.write(path, path.relative_to(PLUGIN).as_posix())

    print(f"{DIST} · version {codex['version']}")
    for name in zipfile.ZipFile(DIST).namelist():
        print(f"  {name}")


if __name__ == "__main__":
    build()
