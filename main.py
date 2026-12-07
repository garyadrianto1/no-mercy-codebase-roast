import os
from pathlib import Path

ENTRY_LINE = "We import a 40MB date library to add one day, and the one day is wrong every February."


def resolve_output_dir():
    import os
    from pathlib import Path
    _chosen = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        os.makedirs(_chosen, exist_ok=True)
        _probe_path = _chosen / ".output_write_probe"
        with open(_probe_path, "w", encoding="utf-8") as _probe_file:
            _probe_file.write("")
        os.remove(_probe_path)
    except OSError:
        return Path.cwd()
    return _chosen
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir)
    return Path("/output")


def main():
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
