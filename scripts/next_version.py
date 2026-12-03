import re
import sys

PATTERN = re.compile(r"v?(\d+)\.(\d+)\.(\d+)")


def next_version(current: str, bump: str) -> str:
    match = PATTERN.fullmatch(current.strip())
    if not match:
        raise ValueError(f"not a version: {current!r}")
    major, minor, patch = (int(part) for part in match.groups())
    if bump == "major":
        return f"v{major + 1}.0.0"
    if bump == "minor":
        return f"v{major}.{minor + 1}.0"
    if bump == "patch":
        return f"v{major}.{minor}.{patch + 1}"
    raise ValueError(f"unknown bump : {bump!r}")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("usage: next_version.py CURRENT BUMP", file=sys.stderr)
        return 2
    try:
        print(next_version(args[0], args[1]))
    except ValueError as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
