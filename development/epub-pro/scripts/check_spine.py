"""Check local EPUB reading-order links without extracting the archive."""
import argparse
import posixpath
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET


def check(path):
    with zipfile.ZipFile(path) as book:
        def xml(name):
            if book.getinfo(name).file_size > 2_000_000:
                raise ValueError("Metadata exceeds the inspection limit")
            return ET.fromstring(book.read(name))

        root = xml("META-INF/container.xml").find(".//{*}rootfile")
        if root is None:
            raise ValueError("Missing rootfile")
        package = root.attrib["full-path"]
        opf = xml(package)
        items = {}
        for item in opf.findall("./{*}manifest/{*}item"):
            key = item.attrib["id"]
            if key in items:
                raise ValueError("Duplicate manifest ID")
            items[key] = item.attrib["href"]
        refs = opf.findall("./{*}spine/{*}itemref")
        if not refs:
            raise ValueError("Empty spine")
        for ref in refs:
            key = ref.attrib["idref"]
            if key not in items:
                raise ValueError("Unknown spine ID")
            href = urlsplit(items[key])
            if href.scheme or href.netloc:
                raise ValueError("Nonlocal spine item")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(package), unquote(href.path)))
            if target not in book.namelist():
                raise ValueError("Missing spine document")
        return len(refs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    print(f"Resolved {check(parser.parse_args().file)} spine entries")
