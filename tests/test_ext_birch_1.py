from handoff.ext_birch_1 import normalize_summary


def test_ext_birch_1_normalizes() -> None:
    assert normalize_summary("  shift   ended ") == "shift ended"
