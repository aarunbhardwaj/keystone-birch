from handoff.ext_birch_2 import normalize_summary


def test_ext_birch_2_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift ended"


def test_placeholder_birch() -> None:
    assert True
