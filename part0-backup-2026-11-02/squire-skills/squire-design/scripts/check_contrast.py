#!/usr/bin/env python3
"""Check WCAG 2.2 contrast ratios for token pairs in references/tokens.css.

Stdlib only. Sources:
  WCAG 1.4.3 Contrast (Minimum): text needs at least 4.5:1, large text at least 3:1.
    https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  WCAG 1.4.11 Non-text Contrast: UI component boundaries, states, graphics at least 3:1.
    https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
  The ratio is never rounded: 4.499 fails 4.5 (same 1.4.3 page).
  Luminance and ratio formulas are the WCAG definitions of relative luminance and contrast ratio.

Usage:
  check_contrast.py [path/to/tokens.css] [--json]
Exit code 0 when every pair passes in every theme, 1 otherwise, 2 on a parse error.
Alpha colors (rgba) are skipped: the pairs below use opaque colors only.
"""
import json
import os
import re
import sys

TEXT = 4.5   # WCAG 1.4.3
UI = 3.0     # WCAG 1.4.11

# (foreground token, background token, minimum ratio, criterion, why this pair exists)
# Token names are written without the --pvds- prefix.
PAIRS = [
    # Body text on every surface it sits on.
    ("text-primary", "background-neutral-0", TEXT, "1.4.3", "body text on a section surface"),
    ("text-primary", "background-neutral-50", TEXT, "1.4.3", "body text on the page"),
    ("text-primary", "background-neutral-100", TEXT, "1.4.3", "body text on a sunken area"),
    ("text-secondary", "background-neutral-0", TEXT, "1.4.3", "sublabel on a section surface"),
    ("text-secondary", "background-neutral-50", TEXT, "1.4.3", "sublabel on the page"),
    ("text-secondary", "background-neutral-100", TEXT, "1.4.3", "sublabel on a sunken area"),
    ("text-placeholder", "background-neutral-0", TEXT, "1.4.3", "filter input placeholder"),
    ("text-link", "background-neutral-0", TEXT, "1.4.3", "link on a section surface"),
    ("text-link", "background-neutral-50", TEXT, "1.4.3", "link on the page"),
    ("text-error", "background-neutral-0", TEXT, "1.4.3", "failed refresh message"),
    ("text-error", "background-neutral-50", TEXT, "1.4.3", "failed refresh message on the page"),
    ("text-warning", "background-neutral-0", TEXT, "1.4.3", "stale source label"),
    ("text-success", "background-neutral-0", TEXT, "1.4.3", "fresh source label"),
    ("text-info", "background-neutral-0", TEXT, "1.4.3", "info label"),
    # Text on filled components.
    ("text-primary", "gray-100", TEXT, "1.4.3", "text on a chip (gray100)"),
    ("text-primary", "gray-200", TEXT, "1.4.3", "text on a badge or tag (gray200)"),
    ("text-secondary", "gray-200", TEXT, "1.4.3", "secondary text on a badge (gray200)"),
    ("text-inverse", "primary-500", TEXT, "1.4.3", "counter text"),
    ("text-inverse", "primary-600", TEXT, "1.4.3", "primary button hover text"),
    ("text-inverse", "error-500", TEXT, "1.4.3", "critical counter text"),
    ("text-inverse", "secondary-700", TEXT, "1.4.3", "tooltip text"),
    # UI components and graphics (1.4.11).
    ("border-normal", "background-neutral-0", UI, "1.4.11", "input and button boundary on a surface"),
    ("border-normal", "background-neutral-50", UI, "1.4.11", "input and button boundary on the page"),
    ("border-focus", "background-neutral-0", UI, "1.4.11", "focus ring on a surface"),
    ("border-focus", "background-neutral-50", UI, "1.4.11", "focus ring on the page"),
    ("primary-500", "background-neutral-0", UI, "1.4.11", "tab underline and counter fill on a surface"),
    ("primary-500", "background-neutral-50", UI, "1.4.11", "tab underline on the page"),
    ("border-error", "background-neutral-0", UI, "1.4.11", "error outline"),
    # Not checked on purpose: border-light is a decorative divider. 1.4.11 covers only borders
    # needed to identify a component, and every row here is identified by its text and spacing.
]

HEX = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def parse_hex(value):
    """Return (r, g, b) in 0..255 for #rgb or #rrggbb. Raise ValueError otherwise."""
    value = value.strip()
    if not HEX.match(value):
        raise ValueError("not an opaque hex color: %r" % value)
    h = value[1:]
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _channel(c):
    s = c / 255.0
    return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb):
    r, g, b = (_channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg, bg):
    """WCAG contrast ratio of two hex colors, unrounded."""
    l1, l2 = relative_luminance(parse_hex(fg)), relative_luminance(parse_hex(bg))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def parse_tokens(css):
    """Return {"light": {...}, "dark_media": {...}, "dark_attr": {...}} of --pvds-* color tokens.

    light      = the first plain :root block(s) outside any @media rule
    dark_media = :root:not([data-theme="light"]) inside @media (prefers-color-scheme: dark)
    dark_attr  = :root[data-theme="dark"]
    Non-color tokens (px, ms, font stacks) are ignored by the caller via parse_hex.
    """
    css = _strip_comments(css)
    themes = {"light": {}, "dark_media": {}, "dark_attr": {}}
    i, n = 0, len(css)
    stack = []  # selectors of open blocks
    buf = ""
    while i < n:
        ch = css[i]
        if ch == "{":
            stack.append(buf.strip())
            buf = ""
        elif ch == "}":
            if not stack:
                raise ValueError("unbalanced braces in tokens file")
            if buf.strip():
                _decl(buf, stack, themes)
            buf = ""
            stack.pop()
        elif ch == ";":
            _decl(buf, stack, themes)
            buf = ""
        else:
            buf += ch
        i += 1
    if stack:
        raise ValueError("unbalanced braces in tokens file")
    return themes


def _decl(text, stack, themes):
    text = text.strip()
    if not text or ":" not in text or not stack:
        return
    name, _, value = text.partition(":")
    name, value = name.strip(), value.strip()
    if not name.startswith("--pvds-"):
        return
    key = name[len("--pvds-"):]
    sel = stack[-1]
    in_dark_media = any("prefers-color-scheme" in s and "dark" in s for s in stack[:-1])
    if in_dark_media:
        themes["dark_media"][key] = value
    elif 'data-theme="dark"' in sel or "data-theme='dark'" in sel:
        themes["dark_attr"][key] = value
    elif len(stack) == 1 and sel == ":root":
        themes["light"][key] = value


def evaluate(tokens, pairs=PAIRS):
    """Return a list of result dicts for one theme's token dict."""
    results = []
    for fg, bg, minimum, criterion, why in pairs:
        row = {"fg": fg, "bg": bg, "min": minimum, "criterion": criterion, "why": why}
        try:
            ratio = contrast_ratio(tokens[fg], tokens[bg])
            row.update(ratio=ratio, passed=ratio >= minimum, fg_value=tokens[fg], bg_value=tokens[bg])
        except KeyError as e:
            row.update(ratio=None, passed=False, error="missing token %s" % e)
        except ValueError as e:
            row.update(ratio=None, passed=False, error=str(e))
        results.append(row)
    return results


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    as_json = "--json" in argv
    default = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "tokens.css")
    path = args[0] if args else default
    try:
        with open(path, encoding="utf-8") as f:
            themes = parse_tokens(f.read())
    except (OSError, ValueError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    report, failed = {}, 0
    for theme in ("light", "dark_media", "dark_attr"):
        if not themes[theme]:
            if theme == "light":
                print("error: no light theme tokens found", file=sys.stderr)
                return 2
            continue  # dark theme is optional
        report[theme] = evaluate(themes[theme])
        failed += sum(1 for r in report[theme] if not r["passed"])
    if as_json:
        print(json.dumps(report, indent=2))
    else:
        for theme, rows in report.items():
            print("== %s ==" % theme)
            for r in rows:
                if r["ratio"] is None:
                    print("ERROR  %-18s on %-24s %s" % (r["fg"], r["bg"], r["error"]))
                else:
                    print("%s  %-18s on %-24s %6.2f:1 (needs %.1f, WCAG %s) %s" % (
                        "pass" if r["passed"] else "FAIL", r["fg"], r["bg"],
                        r["ratio"], r["min"], r["criterion"], r["why"]))
        total = sum(len(v) for v in report.values())
        print("\n%d pairs checked, %d failed" % (total, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
