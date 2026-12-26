"""The wide and narrow charts show the same numbers, and the narrow one is readable on a phone."""

import re
from collections.abc import Callable, Iterator
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from render import CHARTS, DARK, LIGHT, NARROW, WIDE, Chart, _draw, render

PHONE_CHART_WIDTH = 351
"""Pixels a chart gets on prasad.tech at a 390 px viewport."""

SMALLEST_READABLE = 11
"""Smallest type size allowed on a phone, in pixels."""


@pytest.fixture(autouse=True)
def close_figures() -> Iterator[None]:
    yield
    plt.close("all")


def plotted(fig: Figure) -> tuple[list[object], list[object]]:
    """The points of every line and the length of every bar, as drawn."""
    ax = fig.axes[0]
    lines: list[object] = [
        (list(line.get_xdata()), list(line.get_ydata()))  # type: ignore[arg-type]
        for line in ax.lines
    ]
    bars: list[object] = [p.get_width() for p in ax.patches if isinstance(p, Rectangle)]
    return lines, bars


def scales_markers_and_names(fig: Figure) -> tuple[object, ...]:
    """The axis scales, the marked points and the names beside the bars."""
    ax = fig.axes[0]
    markers = [np.asarray(c.get_offsets()).tolist() for c in ax.collections]
    names = [" ".join(t.get_text().split()) for t in ax.get_yticklabels()] if ax.patches else []
    return ax.get_xscale(), ax.get_yscale(), markers, names


def words(fig: Figure) -> list[str]:
    """Title, subtitle, source, axis titles and direct labels, with line breaks undone."""
    ax = fig.axes[0]
    texts = [*fig.texts, *ax.texts, ax.xaxis.label, ax.yaxis.label]
    return [" ".join(text.get_text().split()) for text in texts]


@pytest.mark.parametrize("build", CHARTS)
def test_both_layouts_show_the_same_data_and_words(build: Callable[[], Chart]) -> None:
    chart = build()
    wide, narrow = _draw(chart, LIGHT, WIDE), _draw(chart, LIGHT, NARROW)
    assert any(plotted(wide))
    assert plotted(narrow) == plotted(wide)
    assert words(narrow) == words(wide)
    assert scales_markers_and_names(narrow) == scales_markers_and_names(wide)


@pytest.fixture(scope="module")
def rendered(tmp_path_factory: pytest.TempPathFactory) -> list[Path]:
    return render(tmp_path_factory.mktemp("charts"))


def test_every_chart_has_both_layouts_in_both_modes(rendered: list[Path]) -> None:
    expected = {
        f"{build().slug}{layout.suffix}-{theme.name}.{kind}"
        for build in CHARTS
        for layout in (WIDE, NARROW)
        for theme in (LIGHT, DARK)
        for kind in ("svg", "png")
    }
    assert {path.name for path in rendered} == expected


def test_narrow_type_is_readable_on_a_phone(rendered: list[Path]) -> None:
    narrow = [path for path in rendered if path.suffix == ".svg" and NARROW.suffix in path.name]
    assert len(narrow) == 2 * len(CHARTS)
    for path in narrow:
        svg = path.read_text()
        view_box = re.search(r'viewBox="0 0 ([\d.]+)', svg)
        assert view_box is not None
        scale = PHONE_CHART_WIDTH / float(view_box[1])
        sizes = [float(size) for size in re.findall(r"font-size: ([\d.]+)px", svg)]
        sizes += [float(size) for size in re.findall(r"font: (?:\w+ )*([\d.]+)px", svg)]
        assert len(sizes) == svg.count("<text")
        assert min(sizes) * scale >= SMALLEST_READABLE, path.name
