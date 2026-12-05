"""Small repository consistency check; not a scientific or execution gate."""
import hashlib
import json
import re
import sys
from pathlib import Path


def validate(root):
    root = Path(root).resolve()
    def require(ok, msg):
        if not ok:
            raise ValueError(msg)
    def local(path):
        require(isinstance(path, str) and path and not Path(path).is_absolute(),
                "invalid local path")
        p = root / path
        require(".." not in Path(path).parts and p.resolve().is_relative_to(root)
                and p.is_file(), f"missing or unsafe file: {path}")
        return p
    def load(path):
        obj = json.loads(local(path).read_text(encoding="utf-8"))
        require(isinstance(obj, dict) and type(obj.get("schema_version")) is int
                and obj["schema_version"] == 1, f"invalid schema: {path}")
        return obj
    def nonempty(obj, *fields):
        for k in fields:
            require(isinstance(obj.get(k), str) and obj[k].strip(),
                    f"missing {k}: {obj.get('id', 'record')}")
    def records(path, prefix):
        obj = load(path)
        rows = obj.get("records")
        require(isinstance(rows, list), f"invalid records: {path}")
        out = {}
        for row in rows:
            require(isinstance(row, dict), f"invalid record: {path}")
            i = row.get("id")
            require(isinstance(i, str) and re.fullmatch(prefix + r"[0-9]+", i)
                    and i not in out, f"invalid or duplicate ID: {i}")
            out[i] = row
        return out
    def refs(row, key, index):
        ids = row.get(key, [])
        require(isinstance(ids, list) and all(isinstance(i, str) and i in index for i in ids),
                f"unresolved {key}: {row['id']}")
        require(len(set(ids)) == len(ids), f"duplicate reference: {row['id']}")
        return ids
    def artifacts(items):
        require(isinstance(items, list), "invalid artifact list")
        for a in items:
            require(isinstance(a, dict) and isinstance(a.get("sha256"), str)
                    and re.fullmatch(r"[0-9a-f]{64}", a["sha256"]), "invalid SHA256")
            require(("path" in a) != ("location" in a), "specify path OR external location")
            if "path" in a:
                h = hashlib.sha256(local(a["path"]).read_bytes()).hexdigest()
                require(h == a["sha256"], f"hash mismatch: {a['path']}")
            else:
                nonempty(a, "location")
    state = load("research_context/STATE.json")
    nonempty(state, "repository", "phase", "next_action")
    require(type(state.get("revision")) is int and state["revision"] > 0, "invalid revision")
    for key in ("startup", "selection", "skills", "literature", "data", "paper"):
        local(state["workflow"][key])
    if "guide" in state["workflow"]:
        local(state["workflow"]["guide"])
    for path in state["active_task"]["read"]:
        local(path)
    lit = records("literature/INDEX.json", "L")
    for row in lit.values():
        nonempty(row, "title", "url", "note")
        require(row.get("evidence_level") in {"metadata", "abstract", "full_text",
                "code_inspected", "reproduced"}, "invalid literature evidence level")
    for search in load("literature/INDEX.json")["searches"]:
        nonempty(search, "date", "query", "source", "note")
    data = records("data/INDEX.json", "D")
    for row in data.values():
        nonempty(row, "source", "license", "limitations")
        require(row.get("kind") in {"experimental", "simulated", "synthetic", "other"},
                "invalid data kind")
        require(row.get("status") in {"lead_only", "verified", "unavailable"}, "invalid data status")
        artifacts(row["files"])
        if row["status"] == "verified":
            require(row["license"].lower() != "unverified" and bool(row["files"]),
                    "verified data needs license and file identities")
    runs = records("experiments/INDEX.json", "R")
    for row in runs.values():
        nonempty(row, "note")
        refs(row, "data_ids", data)
        require(row.get("status") in {"proposed", "authorized", "completed", "reviewed",
                "failed", "blocked"}, "invalid run status")
        artifacts(row.get("outputs", []))
        if row["status"] in {"completed", "reviewed"}:
            nonempty(row, "source_commit", "config_path", "environment")
            require(re.fullmatch(r"[0-9a-f]{40}", row["source_commit"]), "invalid source SHA")
            local(row["config_path"])
            require(isinstance(row.get("seeds"), list) and bool(row.get("outputs")), "missing run evidence")
        if row["status"] == "reviewed":
            nonempty(row, "review")
    claims = records("paper/CLAIMS.json", "C")
    for row in claims.values():
        nonempty(row, "statement", "note")
        ids = refs(row, "experiment_ids", runs)
        refs(row, "literature_ids", lit)
        require(row.get("status") in {"proposed", "supported", "rejected"}, "invalid claim status")
        note = row.get("source_note")
        if note is not None:
            require(isinstance(note, dict) and "path" in note, "source note must be local")
            artifacts([note])
        if row["status"] == "supported":
            require(all(runs[i]["status"] == "reviewed" for i in ids)
                    and (bool(ids) or note is not None), "unsupported claim")
    accepted = state.get("accepted_new_scientific_claims")
    require(isinstance(accepted, list) and all(isinstance(i, str) and i in claims
            and claims[i]["status"] == "supported" for i in accepted), "invalid accepted claim")
    return {"literature": len(lit), "data": len(data), "experiments": len(runs), "claims": len(claims)}


if __name__ == "__main__":
    try:
        print("Consistency check passed:", validate(Path(sys.argv[1]) if len(sys.argv) > 1
                                                   else Path(__file__).resolve().parents[1]))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"Consistency check failed: {exc}")
