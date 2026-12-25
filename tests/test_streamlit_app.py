from pathlib import Path

import pytest

from src.wtw.report import ILLUSTRATIVE_NOTE

# streamlit is an app dependency (requirements.txt), not a project one, so CI's
# `uv run --with pytest` skips these; run them where streamlit is installed.
AppTest = pytest.importorskip("streamlit.testing.v1").AppTest

APP = Path(__file__).resolve().parents[1] / "streamlit_app.py"


def _run(fixture: bool = False) -> "AppTest":
    at = AppTest.from_file(str(APP), default_timeout=60).run()
    if fixture:
        at.selectbox[0].select_index(1).run()
    assert not at.exception
    return at


def test_app_labels_fixture_snapshot_illustrative() -> None:
    at = _run(fixture=True)
    assert at.subheader[0].value.endswith("(illustrative)")
    assert ILLUSTRATIVE_NOTE in [w.value for w in at.warning]


def test_app_states_the_strongest_edge_tie_instead_of_picking_by_quantity() -> None:
    callout = _run(fixture=True).info[0].value
    assert callout.startswith("**strongest edge: tie**")
    assert [line[2:10] for line in callout.splitlines() if line.startswith("- ")] == [
        "Vendor A",
        "Vendor B",
        "Vendor D",
    ]


def test_app_opens_public_order_by_default() -> None:
    at = _run()
    assert "2026q4" in at.subheader[0].value
    assert "16 NVIDIA HGX B300 servers" in at.info[0].value
    assert any("do not add quantities" in w.value and "Exascale Labs Holdings" in w.value for w in at.warning)
    assert ILLUSTRATIVE_NOTE not in [w.value for w in at.warning]
