#!/usr/bin/env python3
"""Render resume.md to resume.html with print-oriented styles."""

import pathlib

import markdown

ROOT = pathlib.Path(__file__).resolve().parent
MD_PATH = ROOT / "resume.md"
HTML_PATH = ROOT / "resume.html"
CSS_PATH = ROOT / "resume.css"

CSS = CSS_PATH.read_text()
body = markdown.markdown(MD_PATH.read_text())
html = (
    "<!doctype html><html><head><meta charset='utf-8'>"
    f"<style>\n{CSS}\n</style></head><body>{body}</body></html>"
)
HTML_PATH.write_text(html)
print(f"Wrote {HTML_PATH}")
