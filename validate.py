"""Run with Python 3 and Node.js from any directory. No network required."""
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
ids, references, formulas = {}, [], []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.stack = []
        ids[path] = set()

    def check(self, passed, message):
        if not passed:
            raise ValueError(f"{self.path.name}:{self.getpos()[0]} {message}")

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        self.check(len(fields) == len(attrs), f"Duplicate attribute on {tag}")
        if tag not in VOID:
            self.stack.append(tag)
        if "id" in fields:
            name = fields["id"]
            self.check(name and name not in ids[self.path], f"Bad ID {name}")
            ids[self.path].add(name)
        for key in ("href", "src"):
            if key in fields:
                self.check(fields[key], f"Empty {key}")
                references.append((self.path, fields[key]))

    def handle_startendtag(self, tag, attrs):
        self.check("svg" in self.stack or tag in VOID, f"Self-closing {tag}")
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        self.check(self.stack and self.stack[-1] == tag, f"Unexpected </{tag}>")
        self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "div" and data.strip().startswith("\\"):
            self.check("$" not in data, "Unexpected math delimiter")

    def close(self):
        super().close()
        self.check(not self.stack, f"Unclosed tags {self.stack}")


def check_link(source, ref):
    url = urlsplit(ref)
    if url.scheme in {"https", "http", "mailto"} or url.netloc:
        return False
    if url.scheme:
        raise ValueError(f"Unexpected URL scheme in {ref}")
    path = unquote(url.path)
    target = source
    if path:
        target = ROOT if path.startswith("/") else source.parent
        for part in path.split("/"):
            if part in ("", "."):
                continue
            if part == "..":
                target = target.parent
            else:
                if part not in {child.name for child in target.iterdir()}:
                    raise ValueError(f"{source.name} missing or wrong case for {ref}")
                target /= part
            if not target.resolve().is_relative_to(ROOT):
                raise ValueError(f"Outside site root {ref}")
    if target.is_dir():
        target /= "index.html"
    if not target.is_file() or (url.fragment and unquote(url.fragment) not in ids.get(target, set())):
        raise ValueError(f"{source.name} broken link {ref}")
    return True


for file in ROOT.rglob("*"):
    if not file.is_file() or ".git" in file.parts or file.suffix == ".woff2":
        continue
    if file.suffix not in {".html", ".js", ".css", ".svg", ".md", ".py"}:
        continue
    content = file.read_text(encoding="utf-8")
    if file.suffix == ".html":
        parser = Page(file)
        parser.feed(content)
        parser.close()
        formulas.extend(unescape(f) for f in re.findall(
            r'<div class="equation"[^>]*>(.*?)</div>', content, re.S))
    elif file.suffix == ".js":
        subprocess.run(["node", "--check", str(file)], check=True)
    elif file.suffix == ".css":
        references.extend((file, ref.strip("'\"")) for ref in re.findall(r"url\((.*?)\)", content))
    elif file.suffix == ".svg":
        ElementTree.fromstring(content)

count = sum(check_link(*ref) for ref in references)
if len(ids) < 5 or not (ROOT / ".nojekyll").is_file() or not formulas:
    raise ValueError("Missing site pages, math or .nojekyll")
subprocess.run(["node", "-e", """
const katex = require('./assets/katex/katex.min.js');
for (const tex of JSON.parse(require('fs').readFileSync(0, 'utf8'))) {
    katex.renderToString(tex, {displayMode:true, throwOnError:true});
}
"""], cwd=ROOT, input=json.dumps(formulas).encode(), check=True)
print(f"PASS | {len(ids)} pages | {count} local references | {len(formulas)} equations")
print("UTF-8, tag balance, IDs, paths, SVG, KaTeX and JavaScript syntax passed.")
