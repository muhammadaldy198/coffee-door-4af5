"""Verify the entry line satisfies the published gate."""

from main import LINE


def check_line() -> None:
    assert 1 <= len(LINE) <= 200
    assert 1 <= len(LINE.encode("utf-8")) <= 200
    assert LINE.strip()
    assert "\n" not in LINE
    assert LINE.endswith("unaccompanied")
    assert len(LINE) <= 120


if __name__ == "__main__":
    check_line()
    print("gate ok:", len(LINE), "chars")
