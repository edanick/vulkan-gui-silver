#!/usr/bin/env python3
"""Render this folder's index.html gallery to PNG file(s).

Uses headless Firefox (`--screenshot`, no extra packages needed). If
Playwright ever becomes available it is preferred for exact full-page
captures; otherwise the script stages a themed temp copy of index.html
and screenshots it with a tall viewport.

Usage:
    python3 render_png.py [--theme light|dark|both] [--width 1280]
                          [--height 9000] [--out gallery.png]
                          [--firefox-bin firefox]

Output defaults to gallery.png (light) next to this script, or
gallery-<theme>.png when --theme both is used.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "index.html")


def render_with_playwright(url, out, width, height):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto(url)
        page.wait_for_timeout(600)  # let JS position slider fills et al.
        page.screenshot(path=out, full_page=True)
        browser.close()


def render_with_firefox(firefox, url, out, width, height):
    prof = tempfile.mkdtemp(prefix="ffshot-")
    try:
        cmd = [
            firefox, "--headless", "-no-remote", "-profile", prof,
            "--screenshot", out,
            "--window-size=%d,%d" % (width, height),
            url,
        ]
        env = dict(os.environ, MOZ_HEADLESS="1")
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180, env=env)
        if proc.returncode != 0:
            raise RuntimeError("firefox failed:\n%s\n%s" % (proc.stdout, proc.stderr))
    finally:
        shutil.rmtree(prof, ignore_errors=True)


def stage_themed_copy(theme):
    """Return a file:// URL with data-theme forced; (url, cleanup)."""
    with open(SRC, "r", encoding="utf-8") as f:
        html = f.read()
    marker = 'data-theme="light"'
    if marker not in html:
        raise RuntimeError("theme marker %r not found in index.html" % marker)
    html = html.replace(marker, 'data-theme="%s"' % theme, 1)
    fd, path = tempfile.mkstemp(prefix=".render-%s-" % theme, suffix=".html", dir=HERE)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(html)
    return "file://" + path, lambda: os.path.exists(path) and os.remove(path)


def have_playwright():
    try:
        import playwright  # noqa: F401
        return True
    except ImportError:
        return False


def main():
    ap = argparse.ArgumentParser(description="Render index.html to PNG.")
    ap.add_argument("--theme", default="light", choices=("light", "dark", "both"))
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=9000)
    ap.add_argument("--out", default="gallery.png")
    ap.add_argument("--firefox-bin", default="firefox")
    args = ap.parse_args()

    if not os.path.exists(SRC):
        print("index.html not found next to script", file=sys.stderr)
        return 1

    themes = ("light", "dark") if args.theme == "both" else (args.theme,)
    use_pw = have_playwright()
    if use_pw:
        print("using Playwright")
    else:
        firefox = shutil.which(args.firefox_bin)
        if not firefox:
            print("neither Playwright nor '%s' found" % args.firefox_bin, file=sys.stderr)
            return 1
        print("using", firefox)

    rc = 0
    for theme in themes:
        out = args.out
        if args.theme == "both":
            base, ext = os.path.splitext(args.out)
            out = "%s-%s%s" % (base, theme, ext or ".png")
        out = out if os.path.isabs(out) else os.path.join(HERE, out)
        url, cleanup = stage_themed_copy(theme)
        try:
            if use_pw:
                render_with_playwright(url, out, args.width, args.height)
            else:
                render_with_firefox(firefox, url, out, args.width, args.height)
        except Exception as e:  # noqa: BLE001
            print("FAILED [%s]: %s" % (theme, e), file=sys.stderr)
            rc = 1
        finally:
            cleanup()
        if rc == 0 and (not os.path.exists(out) or os.path.getsize(out) == 0):
            print("FAILED [%s]: no output written" % theme, file=sys.stderr)
            rc = 1
        elif rc == 0:
            print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))
    return rc


if __name__ == "__main__":
    sys.exit(main())
