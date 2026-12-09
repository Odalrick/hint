from hypothesis import given, strategies as st
import pytest

from hint import page_a, render

CURRENT = "https://notes.test/scripts/catalogue/things?q=dollars"


@pytest.mark.parametrize(
    "address",
    [
        "things?q=dollars",
        "./things?q=dollars",
        "../catalogue/things?q=dollars",
        "https://notes.test/scripts/catalogue/things?q=dollars",
    ],
)
def test_the_current_page_is_a_span(address: str) -> None:
    rendered = render(page_a(CURRENT, ["x"], {"href": address, "class": "c"}))
    assert rendered == '<span class="c" aria-current="page">x</span>'


def test_the_current_page_overrides_a_callers_aria_current() -> None:
    attrs = {"href": "things?q=dollars", "aria-current": "true"}
    assert render(page_a(CURRENT, ["x"], attrs)) == '<span aria-current="page">x</span>'


def test_another_page_is_an_absolute_link() -> None:
    rendered = render(
        page_a(CURRENT, ["x"], {"href": "things", "aria-current": "true"})
    )
    assert rendered == (
        '<a aria-current="true" href="https://notes.test/scripts/catalogue/things">x</a>'
    )


@pytest.mark.parametrize("address", ["#tags", "#"])
def test_a_fragment_is_a_link_as_written(address: str) -> None:
    rendered = render(page_a(CURRENT, ["x"], {"href": address}))
    assert rendered == f'<a href="{address}">x</a>'


def test_the_current_page_with_a_fragment_is_a_link() -> None:
    rendered = render(page_a(CURRENT, ["x"], {"href": "things?q=dollars#tags"}))
    assert rendered == (
        '<a href="https://notes.test/scripts/catalogue/things?q=dollars#tags">x</a>'
    )


@pytest.mark.parametrize(
    "address", ["javascript:alert(1)", "data:text/html,x", "ftp://x.org/"]
)
def test_a_non_web_address_is_a_span(address: str) -> None:
    assert render(page_a(CURRENT, ["x"], {"href": address})) == "<span>x</span>"


def test_a_missing_href_is_a_span() -> None:
    assert render(page_a(CURRENT, ["x"], {})) == "<span>x</span>"


def test_two_href_keys_are_a_span() -> None:
    assert (
        render(page_a(CURRENT, ["x"], {"href": "a", "HREF": "b"})) == "<span>x</span>"
    )


@given(st.text())
def test_any_address_renders_as_text_or_a_link(address: str) -> None:
    rendered = render(page_a(CURRENT, [], {"href": address}))
    assert rendered.startswith(
        ("<span", '<a href="#', '<a href="http://', '<a href="https://'),
    )
