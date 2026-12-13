"""Offline preview of a small AastraIPPhoneTextMenu subset."""
import argparse
from pathlib import Path
from xml.etree import ElementTree as ET


def preview(raw: bytes, selected: int = 1) -> str:
    if len(raw) > 16384:
        raise ValueError("Menu exceeds 16 KiB")
    text = raw.decode("utf-8-sig")
    if "<!" in text or "<?" in text or not text.isprintable() and not all(
            c.isprintable() or c in "\r\n\t" for c in text):
        raise ValueError("Use plain XML without declarations or control characters")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as error:
        raise ValueError(f"Malformed menu: {error}") from error
    if root.tag != "AastraIPPhoneTextMenu" or [e.tag for e in root] != [
            "Title", *(["MenuItem"] * (len(root)-1))]:
        raise ValueError("Expected a TextMenu with Title followed by MenuItems")
    if not 1 <= selected < len(root):
        raise ValueError("Choose an existing menu item, starting at 1")

    def label(node: ET.Element) -> str:
        value = " ".join((node.text or "").split())
        if len(node) or not value or not value.isascii():
            raise ValueError("Use nonempty ASCII labels and destinations")
        return value

    rows = [label(root[0])]
    for index, item in enumerate(root[1:], 1):
        if [child.tag for child in item] != ["Prompt", "URI"]:
            raise ValueError("Each item needs Prompt followed by URI")
        label(item[1])  # Inert text. Never open or fetch a destination.
        rows.append(("> " if index == selected else "  ") + label(item[0]))
    edge = "+" + "-" * 24 + "+"
    return "\n".join([edge, *(f"|{row[:24]:24}|" for row in rows), edge])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("menu", type=Path, nargs="?", default=Path(__file__).with_name("menu.xml"))
    parser.add_argument("--select", type=int, default=1)
    args = parser.parse_args()
    try:
        with args.menu.open("rb") as source:
            print(preview(source.read(16385), args.select))
    except (OSError, ValueError) as error:
        parser.error(str(error))
