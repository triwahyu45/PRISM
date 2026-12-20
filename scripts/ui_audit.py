#!/usr/bin/env python3
"""Audit static HTML for common accessibility and mobile layout issues."""

import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

FIXED_WIDTH = re.compile(r"(?:^|[;{])\s*width\s*:\s*(\d+(?:\.\d+)?|\.\d+)px\b", re.I)
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)
HTTP = re.compile(r"\bhttp://", re.I)
RESOURCE_ATTRS = {"src", "href", "srcset", "poster", "data", "xlink:href"}
SVG_CONTENT = {"path", "circle", "ellipse", "line", "polygon", "polyline", "rect",
               "text", "use", "image", "foreignobject"}
SVG_HIDDEN = {"defs", "symbol", "clippath", "mask", "pattern", "marker"}


class UIAudit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues = []
        self.ids = set()
        self.doctype = self.viewport = self.title = False
        self.in_title = self.in_style = False
        self.svg = []
        self.style = []
        self.style_line = 1

    def issue(self, code, detail, line=None):
        self.issues.append({"code": code, "detail": detail,
                            "line": self.getpos()[0] if line is None else line})

    def handle_decl(self, decl):
        self.doctype |= decl.strip().casefold() == "doctype html"

    def css(self, source, line):
        css = CSS_COMMENT.sub(lambda match: "\n" * match[0].count("\n"), source)
        for match in FIXED_WIDTH.finditer(css):
            if float(match[1]) > 420:
                self.issue("fixed-width", f"{match[1]}px may overflow a 375px viewport",
                           line + css.count("\n", 0, match.start(1)))
        if re.search(r"""url\(\s*['"]?http://""", css, re.I):
            self.issue("insecure-http", "CSS uses an HTTP resource", line)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            value = attrs["id"]
            if value in self.ids:
                self.issue("duplicate-id", f"id {value!r} appears more than once")
            self.ids.add(value)
        if tag == "meta" and (attrs.get("name") or "").casefold() == "viewport":
            self.viewport |= bool((attrs.get("content") or "").strip())
        if tag == "title" and not self.svg:
            self.in_title = True
        if tag == "img":
            if attrs.get("alt") is None:
                self.issue("missing-alt", "image has no alt attribute")
            dimensions = [attrs.get(key) or "" for key in ("width", "height")]
            if any(not re.fullmatch(r"[0-9]+", value) or not value.strip("0") for value in dimensions):
                self.issue("image-cls", "image needs positive width and height attributes")
        if any(HTTP.search(attrs.get(key) or "") for key in RESOURCE_ATTRS):
            self.issue("insecure-http", f"{tag} uses an HTTP URL")
        if attrs.get("style"):
            self.css(attrs["style"], self.getpos()[0])
        if tag == "style":
            self.in_style = True
            self.style_line = self.getpos()[0]
        if tag == "svg":
            self.svg.append({"line": self.getpos()[0], "has_content": False, "hidden": []})
        elif self.svg:
            frame = self.svg[-1]
            if tag in SVG_HIDDEN:
                frame["hidden"].append(tag)
            elif tag in SVG_CONTENT and not frame["hidden"]:
                frame["has_content"] = True

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "title" and not self.svg:
            self.in_title = False
        if tag == "style" and self.in_style:
            self.css("".join(self.style), self.style_line)
            self.style.clear()
            self.in_style = False
        if tag == "svg" and self.svg:
            frame = self.svg.pop()
            if not frame["has_content"]:
                self.issue("empty-svg", "SVG has no graphical content", frame["line"])
            elif self.svg and not self.svg[-1]["hidden"]:
                self.svg[-1]["has_content"] = True
        elif self.svg and self.svg[-1]["hidden"] and tag == self.svg[-1]["hidden"][-1]:
            self.svg[-1]["hidden"].pop()

    def handle_data(self, data):
        if self.in_title and data.strip():
            self.title = True
        if self.in_style:
            self.style.append(data)

    def finish(self):
        self.close()
        if self.in_style:
            self.handle_endtag("style")
        while self.svg:
            self.handle_endtag("svg")
        for exists, key in ((self.doctype, "doctype"), (self.viewport, "viewport"), (self.title, "title")):
            if not exists:
                self.issue(f"missing-{key}", f"missing or empty HTML {key}", 1)
        return self.issues


def audit(source):
    parser = UIAudit()
    parser.feed(source)
    return parser.finish()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        issues = audit(args.html.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        print(json.dumps({"error": str(error)}) if args.json else f"Error: {error}")
        return 1
    result = {"passed": not issues, "issues": issues}
    if args.json:
        print(json.dumps(result))
    else:
        print(f"{len(issues)} issue(s)")
        for issue in issues:
            print(f"line {issue['line']} [{issue['code']}] {issue['detail']}")
    return int(args.strict and bool(issues))


if __name__ == "__main__":
    sys.exit(main())
