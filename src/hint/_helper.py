"""Conveniences built on the core vocabulary.

Internal module. These are *just* helpers over :mod:`hint._core` — the public boundary
re-exports them flat, so callers do not see the distinction, but internally they live
here, apart from the core vocabulary, and this module is expected to grow. Import these
names from the package boundary (``hint``), not from here.
"""

from urllib.parse import urljoin, urlsplit, urlunsplit

from hint._core import Element, ElementOrStr, Renderable, element, render_stream

_WEB_SCHEMES = frozenset({"http", "https"})


def render(node: Renderable) -> str:
    """Render a description tree to an HTML string, escaping text and attributes.

    Drives :func:`render_stream` and joins its output. Raises ``ValueError`` if the
    tree contains a :class:`Hole` — an eager render cannot resolve one.
    """
    parts: list[str] = []
    for run, hole in render_stream(node):
        parts.append(run)
        if hole is not None:
            message = f"render() cannot resolve hole {hole.name!r}; use render_stream"
            raise ValueError(message)
    return "".join(parts)


def safe_a(content: list[ElementOrStr], attrs: dict[str, str]) -> Element:
    """Build an ``a`` that links only to a web page: ``http`` or ``https``, with a host.

    Or to a place within this page: a fragment alone (``#header``, ``#``) is the one
    relative address allowed, since it cannot carry a scheme.

    For addresses from stored data that someone else may have written. The ``href`` is
    parsed and the rendered one rebuilt from its parts, so the stored value never
    reaches the page — only what the check judged. A refused or missing address
    renders the children in a ``span`` with the other attributes, so a bad value
    degrades to text rather than failing the page. HTML attribute names ignore case,
    so ``HREF`` is checked too, and two spellings of it are refused.
    """
    address, others = _split_href(attrs)
    checked = None if address is None else _checked(address)
    if checked is None:
        return element("span")(content, others)
    return element("a")(content, {**others, "href": checked})


def page_a(current: str, content: list[ElementOrStr], attrs: dict[str, str]) -> Element:
    """Build an ``a`` that is never a link to the page it is on.

    ``current`` is the absolute URL of the page being rendered. The ``href`` is resolved
    against it, as a browser resolves it on a click; when that is exactly ``current``,
    the children render in a ``span`` with the other attributes and
    ``aria-current="page"``, so it takes the link's place and box. Otherwise the link is
    to the resolved, absolute URL, with the caller's attributes as given — including an
    ``aria-current`` the caller set to mark the current section, which is theirs to
    know. A fragment alone is a place within this page, never the page itself: it is
    always a link, and left relative. The resolved address must pass ``safe_a``'s check,
    or the children render in a plain ``span``.
    """
    address, others = _split_href(attrs)
    if address is None:
        return element("span")(content, others)
    fragment = _checked_fragment(address)
    if fragment is not None:
        return element("a")(content, {**others, "href": fragment})
    try:
        resolved = urljoin(current, address)
    except ValueError:
        return element("span")(content, others)
    checked = _checked(resolved)
    if checked is None:
        return element("span")(content, others)
    if checked == current:
        return element("span")(content, {**others, "aria-current": "page"})
    return element("a")(content, {**others, "href": checked})


def _split_href(attrs: dict[str, str]) -> tuple[str | None, dict[str, str]]:
    """Split off the one ``href``, in any case, from the rest; ``None`` for none or two.

    HTML attribute names ignore case, so two spellings of ``href`` are two answers to
    one question, and neither is trusted.
    """
    addresses = [value for name, value in attrs.items() if name.lower() == "href"]
    others = {name: value for name, value in attrs.items() if name.lower() != "href"}
    return (addresses[0] if len(addresses) == 1 else None), others


def _checked(address: str) -> str | None:
    """Rebuild the address from its parts when it is a web page or a fragment alone."""
    fragment = _checked_fragment(address)
    if fragment is not None:
        return fragment
    try:
        parts = urlsplit(address)
    except ValueError:
        return None
    if parts.scheme not in _WEB_SCHEMES or not parts.netloc:
        return None
    return urlunsplit(parts)


def _checked_fragment(address: str) -> str | None:
    """Rebuild the address when it is only a fragment: a place within the page.

    Asked of the address as well as its parts, since ``urlsplit`` drops the ``#`` of an
    empty fragment: ``#`` and the empty address parse alike, and only one is a link.
    """
    try:
        parts = urlsplit(address)
    except ValueError:
        return None
    if "#" not in address or parts.scheme or parts.netloc or parts.path or parts.query:
        return None
    return f"#{parts.fragment}"
