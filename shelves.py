"""Search the local catalog or rebuild its GitHub index."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
LEVELS = ("Built", "Port", "Model", "Study")


def read_catalog() -> list[dict]:
    items = json.loads((ROOT / "catalog.json").read_text(encoding="utf8"))
    if not isinstance(items, list) or not items:
        raise ValueError("Empty or invalid catalog")
    names = set()
    for item in items:
        for key in ("room", "name", "story", "evidence", "level", "plan"):
            value = item.get(key)
            if not isinstance(value, str) or not value.strip() or any(c in value for c in "|\r\n<>"):
                raise ValueError(f"Invalid {key}")
        if item["level"] not in LEVELS or item["name"].casefold() in names:
            raise ValueError(item["name"])
        names.add(item["name"].casefold())
        if not isinstance(item.get("links"), list) or not item["links"]:
            raise ValueError("Missing references")
        for link in item["links"]:
            url = urlsplit(link)
            if url.scheme != "https" or not url.hostname or url.username or any(c in link for c in " ()<>\r\n"):
                raise ValueError("Invalid reference")
    return items


def render(items: list[dict]) -> str:
    rooms = list(dict.fromkeys(i["room"] for i in items))
    lines = ["# The stacks", "", "[Entrance](README.md) · [Working examples](lab/README.md) · [Raw catalog](catalog.json)", "",
             "An **Archive** year belongs to the item record. It does not establish a release date or a shutdown. "
             "Numbered links open evidence. The last column is our assessment.", "",
             "**Built** · runnable subset &nbsp; **Port** · bounded rewrite idea &nbsp; "
             "**Model** · simulated behavior &nbsp; **Study** · more evidence needed", ""]
    for room in rooms:
        lines.append(f"- [{room}](#{room.lower().replace(' ', '-').replace(',', '')})")
    for room in rooms:
        lines.extend(["", "## " + room, "", "Artifact and sources | What survives | What to try", "---|---|---"])
        for item in items:
            if item["room"] != room:
                continue
            refs = " · ".join(f"[{i}]({link})" for i, link in enumerate(item["links"], 1))
            level = "[Built](lab/README.md)" if item["level"] == "Built" else item["level"]
            lines.append(f"**{item['name']}**<br>{item['evidence']} · {refs} | {item['story']} | **{level}** · {item['plan']}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--level", choices=LEVELS)
    parser.add_argument("--build", action="store_true")
    args = parser.parse_args()
    try:
        items = read_catalog()
        if args.build:
            (ROOT / "CATALOG.md").write_text(render(items), encoding="utf8")
        else:
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf8")
            hits = [i for i in items if (not args.level or i["level"] == args.level)
                    and args.query.casefold() in json.dumps(i, ensure_ascii=False).casefold()]
            for hit in hits:
                print(f"{hit['name']} · {hit['evidence']} · {hit['level']}\n  {hit['plan']}\n  {hit['links'][0]}")
            if not hits:
                print("No matching entries.")
    except (OSError, ValueError) as error:
        parser.error(str(error))
