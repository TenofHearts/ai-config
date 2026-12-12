"""Load shared Codex preferences without selecting a writable profile."""

import json
import os
from pathlib import Path
import sys
import tomllib


def overrides(settings, prefix=()):
    for key, value in settings.items():
        path = (*prefix, key)
        if isinstance(value, dict):
            yield from overrides(value, path)
        else:
            yield "-c"
            yield f"{'.'.join(path)}={json.dumps(value, ensure_ascii=False)}"


if __name__ == "__main__":
    config = Path(__file__).with_name("dotfiles.config.toml")
    with config.open("rb") as profile:
        settings = tomllib.load(profile)
    os.execvp("codex", ["codex", *overrides(settings), *sys.argv[1:]])
