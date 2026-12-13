"""Project one current GitHub REST repository response into a subset of v2."""
import json
import sys


def project(repo: dict) -> dict:
    if not isinstance(repo, dict) or not isinstance(repo.get("owner"), dict):
        raise ValueError("Expected a GitHub repository with owner")
    fields = {"name": str, "html_url": str, "fork": bool, "private": bool,
              "forks_count": int, "description": (str, type(None)), "language": (str, type(None))}
    for key, expected in fields.items():
        if key not in repo or not isinstance(repo[key], expected):
            raise ValueError(f"Invalid or missing {key}")
    owner = repo["owner"].get("login")
    if not isinstance(owner, str) or not owner or not repo["name"]:
        raise ValueError("Missing owner login or repository name")
    if type(repo["forks_count"]) is not int or repo["forks_count"] < 0:
        raise ValueError("Invalid fork count")
    if repo["private"] or not repo["html_url"].startswith("https://github.com/"):
        raise ValueError("Only public github.com repositories are supported")
    result = {key: repo[key] for key in ("name", "description", "language", "private", "fork")}
    result.update(owner=owner, url=repo["html_url"], forks=repo["forks_count"])
    return {"repository": result}


if __name__ == "__main__":
    try:
        raw = sys.stdin.buffer.read(1048577)
        if len(raw) > 1048576:
            raise ValueError("Input exceeds 1 MiB")
        print(json.dumps(project(json.loads(raw.decode("utf-8-sig"))), indent=2))
    except (RecursionError, ValueError) as error:
        sys.exit(f"Cannot convert repository: {error}")
