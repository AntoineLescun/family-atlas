"""Validate a reader export and build a local interactive proof. Python 3.9+."""
import json
import math
from pathlib import Path
import sys


def check(ok, message):
    if not ok:
        raise ValueError(message)


def review(data):
    required = {
        "sources": ("id", "citation"),
        "people": ("id", "name", "branch", "dates", "refs"),
        "links": ("parent", "child", "status", "refs"),
        "events": ("title", "year", "place", "text", "people", "status", "refs"),
    }
    optional = {"people": ("aliases",), "events": ("lat", "lon")}
    clean = {"title": data["title"]}
    check(isinstance(clean["title"], str) and clean["title"].strip(), "Missing title")
    ids = set()
    for kind, fields in required.items():
        clean[kind] = []
        check(isinstance(data[kind], list), kind)
        for row in data[kind]:
            tag = kind + " " + str(len(clean[kind]) + 1)
            check(row.get("approved") is True, tag + " lacks reader approval")
            check(row.get("private") is False, tag + " privacy not cleared")
            record = {k: row[k] for k in fields}
            for key in optional.get(kind, ()):
                if key in row:
                    record[key] = row[key]
            for key, value in record.items():
                if key in ("refs", "people", "aliases"):
                    check(isinstance(value, list) and value and
                          all(isinstance(x, str) and x.strip() for x in value), tag + " " + key)
                elif key == "year":
                    check(value is None or type(value) is int, tag + " year")
                elif key in ("lat", "lon"):
                    limit = 90 if key == "lat" else 180
                    check(type(value) in (float, int) and math.isfinite(value)
                          and abs(value) <= limit, tag + " coordinates")
                else:
                    check(isinstance(value, str) and value.strip(), tag + " " + key)
            if "id" in record:
                check(record["id"] not in ids, tag + " duplicate ID")
                ids.add(record["id"])
            if "status" in record:
                check(record["status"] in ("established", "probable", "possible", "disputed"),
                      tag + " status")
            check(("lat" in record) == ("lon" in record), tag + " incomplete coordinates")
            clean[kind].append(record)
    people = {p["id"] for p in clean["people"]}
    sources = {s["id"] for s in clean["sources"]}
    check(people, "Need at least one person")
    parents = {pid: set() for pid in people}
    for row in clean["people"] + clean["links"] + clean["events"]:
        check(set(row["refs"]) <= sources, "Missing citation")
    for event in clean["events"]:
        check(set(event["people"]) <= people, "Unknown event participant")
    for edge in clean["links"]:
        a, b = edge["parent"], edge["child"]
        check({a, b} <= people, "Unknown relative")
        check(a not in parents[b], "Duplicate link")
        parents[b].add(a)
    levels = {}
    while parents:
        ready = [pid for pid in parents if parents[pid] <= levels.keys()]
        check(ready, "Ancestry cycle, resolve or separate hypotheses")
        for pid in ready:
            levels[pid] = 1 + max((levels[x] for x in parents.pop(pid)), default=0)
    for person in clean["people"]:
        person["level"] = levels[person["id"]]
    return clean


if __name__ == "__main__":
    source, target = map(Path, sys.argv[1:])
    data = review(json.loads(source.read_text(encoding="utf-8")))
    template = Path(__file__).with_name("proof.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=True).replace("<", r"\u003c")
    with target.open("x", encoding="utf-8") as stream:
        stream.write(template.replace("/*DATA*/", payload))
    print({k: len(data[k]) for k in ("people", "links", "events", "sources")})
