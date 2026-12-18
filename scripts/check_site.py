#!/usr/bin/env python3
"""Dependency-free validation for local HTML/CSS assets in the static site."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKIP_SCHEMES = {"http", "https", "mailto", "tel", "data", "javascript"}
errors: list[str] = []
checked = 0


class RefParser(HTMLParser):
    def __init__(self, source: Path) -> None:
        super().__init__(convert_charrefs=True)
        self.source = source

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        global checked
        values = dict(attrs)
        for attr in ("href", "src", "poster"):
            value = values.get(attr)
            if not value:
                continue
            parsed = urlsplit(value.strip())
            if parsed.scheme.lower() in SKIP_SCHEMES or value.startswith("#"):
                continue
            if parsed.netloc:
                continue
            target = unquote(parsed.path)
            if not target:
                continue
            candidate = (self.source.parent / target).resolve() if not target.startswith("/") else (ROOT / target.lstrip("/")).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{self.source.relative_to(ROOT)}: reference escapes site root: {value}")
                continue
            if candidate.is_dir():
                candidate = candidate / "index.html"
            checked += 1
            if not candidate.is_file():
                errors.append(f"{self.source.relative_to(ROOT)}: missing {attr} target: {value}")


def validate_public_product_copy() -> None:
    """Keep public promises aligned with the current Discord billing and route policy."""
    pages = {
        name: re.sub(r"\s+", " ", (ROOT / name).read_text(encoding="utf-8")).lower()
        for name in (
            "index.html",
            "privacy.html",
            "terms.html",
            "commands.html",
            "guides/index.html",
        )
    }
    home = pages["index.html"]
    privacy = pages["privacy.html"]
    terms = pages["terms.html"]
    commands = pages["commands.html"]
    guides = pages["guides/index.html"]

    for stale in (
        "a small daily starter allowance",
        "starter messages are limited each day",
        "a few free messages each day",
        "starter messages reset at 00:00 utc",
    ):
        if stale in home or stale in terms:
            errors.append(f"public product copy: outdated starter promise remains: {stale}")

    if "permissions=8" in home or "permissions=310043077648" not in home:
        errors.append("index.html: Discord invite must use the application's least-privilege permission set")
    if "free mode is the default" not in home or "paid mode" not in home:
        errors.append("index.html: Free/Paid policy explanation is missing")
    if "disabled by default" not in privacy or "dashboard inference never uses it" not in privacy:
        errors.append("privacy.html: shared-route and disabled-starter disclosure is incomplete")
    if "disabled by default" not in terms or "no daily starter allowance" not in terms:
        errors.append("terms.html: unavailable starter allowance must not be promised")
    if "/aimode" not in commands or "free mode" not in commands or "paid mode" not in commands:
        errors.append("commands.html: /aimode Free/Paid guidance is missing")
    if "free mode is the default" not in guides or "starter backend is disabled by default" not in guides:
        errors.append("guides/index.html: provider billing and starter policy is incomplete")


def main() -> int:
    global checked
    html_files = sorted(ROOT.rglob("*.html"))
    if not html_files:
        print("ERROR: no HTML pages found")
        return 1

    for html_file in html_files:
        parser = RefParser(html_file)
        try:
            parser.feed(html_file.read_text(encoding="utf-8"))
            parser.close()
        except Exception as exc:  # noqa: BLE001 - report validation failures
            errors.append(f"{html_file.relative_to(ROOT)}: parse/read error: {exc}")

    for css_file in sorted(ROOT.rglob("*.css")):
        content = css_file.read_text(encoding="utf-8")
        for match in re.finditer(r"url\((?:['\"])?([^'\")]+)", content):
            value = match.group(1).strip()
            parsed = urlsplit(value)
            if parsed.scheme.lower() in SKIP_SCHEMES or value.startswith("#") or parsed.netloc:
                continue
            candidate = (css_file.parent / unquote(parsed.path)).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{css_file.relative_to(ROOT)}: CSS URL escapes site root: {value}")
                continue
            checked += 1
            if not candidate.is_file():
                errors.append(f"{css_file.relative_to(ROOT)}: missing CSS asset: {value}")

    validate_public_product_copy()

    if errors:
        print(f"FAILED: {len(errors)} validation issue(s) across {len(html_files)} HTML files")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"OK: checked {len(html_files)} HTML pages and {checked} local references")
    print("NOTE: external links, JavaScript runtime behavior, and dashboard API integration are not tested.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
