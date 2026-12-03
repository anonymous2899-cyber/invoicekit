import pytest

from scripts.next_version import main, next_version


@pytest.mark.parametrize(
    "current, bump, expected",
    [
        ("v1.0.0", "patch", "v1.0.1"),
        ("v1.0.0", "minor", "v1.1.0"),
        ("v1.4.2", "major", "v2.0.0"),
        ("1.2.3", "minor", "v1.3.0"),
        ("v0.0.0", "patch", "v0.0.1"),
    ],
)
def test_next_version(current, bump, expected):
    assert next_version(current, bump) == expected


@pytest.mark.parametrize("current", ["", "v1.0", "release-1", "v1.0.0-beta"])
def test_rejects_bad_versions(current):
    with pytest.raises(ValueError, match="not a version"):
        next_version(current, "patch")


def test_rejects_unknown_bump():
    with pytest.raises(ValueError, match="unknown bump"):
        next_version("v1.0.0", "huge")


def test_cli(capsys):
    assert main(["v1.1.0", "patch"]) == 0
    assert capsys.readouterr().out.strip() == "v1.1.1"
    assert main(["oops", "patch"]) == 1
    assert main([]) == 2
