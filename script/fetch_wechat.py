#!/usr/bin/env python3
"""Fetch a public WeChat article and its images into a local staging directory.

    python3 script/fetch_wechat.py 'https://mp.weixin.qq.com/s/ARTICLE' /tmp/article
    python3 script/fetch_wechat.py URL /tmp/article --html /path/to/saved.html

Uses Python's standard library. Saves source.html, structured body.json,
metadata.json and images/. It does not create posts or run page scripts.
The structured body preserves headings, emphasis, captions and paragraph styles
for editorial conversion: some WeChat headings are styled paragraphs.
"""
import argparse
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
ATTRS = {"id", "class", "style", "href", "src", "data-src", "alt", "data-w",
         "data-ratio", "title", "width", "height"}


@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self):
        return "".join(child if isinstance(child, str) else child.text()
                       for child in self.children)

    def data(self):
        return {"tag": self.tag,
                "attrs": {k: v for k, v in self.attrs.items() if k in ATTRS},
                "children": [c if isinstance(c, str) else c.data()
                             for c in self.children
                             if not isinstance(c, Node) or c.tag not in {"script", "style"}]}


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                return

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def get(url, limit):
    if urlsplit(url).scheme not in {"https", "http"}:
        raise ValueError("Expected an HTTP(S) URL")
    request = Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "text/html,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    })
    with urlopen(request, timeout=35) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Response exceeds the download size limit")
    return data


def image_extension(data):
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith((b"GIF87a", b"GIF89a")):
        return ".gif"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    raise ValueError("Image response is not PNG, JPEG, GIF or WebP")


def extract(source, url):
    doc = Document()
    doc.feed(source)
    content = next((n for n in doc.root.walk()
                    if n.attrs.get("id") == "js_content"), None)
    if content is None or not content.text().strip():
        raise ValueError("No article body found; the response may be a verification or error page")
    meta = {n.attrs.get("property") or n.attrs.get("name"): n.attrs.get("content")
            for n in doc.root.walk() if n.tag == "meta"}
    timestamp = re.search(r'var\s+ct\s*=\s*["\'](\d+)["\']', source)
    published = None
    if timestamp:
        published = datetime.fromtimestamp(
            int(timestamp[1]), timezone(timedelta(hours=8))).isoformat()
    metadata = {"url": url, "title": meta.get("og:title"),
                "author": meta.get("author") or meta.get("og:article:author"),
                "description": meta.get("description") or meta.get("og:description"),
                "published": published, "images": []}
    for node in content.walk():
        if node.tag != "img":
            continue
        src = node.attrs.get("data-src") or node.attrs.get("src", "")
        if urlsplit(src).scheme not in {"https", "http"}:
            continue
        metadata["images"].append({"url": src, "alt": node.attrs.get("alt", ""),
                                   "file": None})
    return content, metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url")
    parser.add_argument("output", type=Path, help="New staging directory, outside the public site")
    parser.add_argument("--html", type=Path, help="Parse a saved HTML file instead of fetching it")
    parser.add_argument("--no-images", action="store_true", help="Extract image URLs without downloading")
    args = parser.parse_args()
    if urlsplit(args.url).hostname != "mp.weixin.qq.com":
        parser.error("Expected an mp.weixin.qq.com article URL")
    output = args.output.resolve()
    if output.exists():
        parser.error("Output directory already exists; choose a new staging directory")
    try:
        source = (args.html.read_text(encoding="utf-8") if args.html
                  else get(args.url, 20 * 1024 * 1024).decode("utf-8"))
        content, metadata = extract(source, args.url)
        output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="wechat-", dir=output.parent) as tmp:
            staged = Path(tmp) / "article"
            staged.mkdir()
            if not args.no_images and metadata["images"]:
                (staged / "images").mkdir()
                downloaded = {}
                for number, item in enumerate(metadata["images"], 1):
                    if item["url"] not in downloaded:
                        data = get(item["url"], 20 * 1024 * 1024)
                        name = f"images/{number:02d}{image_extension(data)}"
                        (staged / name).write_bytes(data)
                        downloaded[item["url"]] = name
                    item["file"] = downloaded[item["url"]]
            (staged / "source.html").write_text(source, encoding="utf-8")
            for name, data in [("body.json", content.data()), ("metadata.json", metadata)]:
                (staged / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                                          encoding="utf-8")
            staged.rename(output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"fetch_wechat: {error}\n")
    print(f"{metadata['title']} — {metadata['published']}")
    print(f"{len(metadata['images'])} image(s); staged in {output}")


if __name__ == "__main__":
    main()
