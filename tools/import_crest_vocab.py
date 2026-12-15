import argparse
import csv
import json
import re
import unicodedata
from pathlib import Path

from docx import Document


def key(text):
    return unicodedata.normalize("NFKC", text).casefold().strip()


def word(en, zh):
    return {"en": en, "pos": "", "zh": zh, "ex": ""}


def merge_group(group, title, source_words):
    group["title"] = title
    by_key = {key(w["en"]): w for w in group["words"]}
    for en, zh in source_words:
        normalized = key(en)
        if normalized in by_key:
            existing = by_key[normalized]
            if not existing.get("zh") and zh:
                existing["zh"] = zh
            continue
        entry = word(en.strip(), zh.strip())
        group["words"].append(entry)
        by_key[normalized] = entry


def csv_grade(csv_path, out_path):
    projects = {}
    with csv_path.open("r", encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            unit = int(row["No."])
            projects.setdefault(unit, {"title": row["Project"], "words": []})
            projects[unit]["words"].append((row["English"].strip(), row["Chinese"].strip()))

    data = json.loads(out_path.read_text(encoding="utf-8"))
    for unit in range(1, 9):
        project = projects[unit]
        group = data["groups"][unit - 1]
        project_title = re.sub(r"^\d+\s+", "", project["title"]).strip()
        merge_group(group, f"Unit {unit} · {project_title}", project["words"])
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return data


def docx_projects(docx_path):
    document = Document(str(docx_path))
    projects = {}
    for table in document.tables:
        for row in table.rows:
            cells = [re.sub(r"\s+", " ", cell.text.strip()) for cell in row.cells]
            if len(cells) < 4:
                continue
            header = re.match(r"^([1-8])\s+(.+)$", cells[0])
            if header:
                unit = int(header.group(1))
                projects[unit] = {"title": header.group(2).strip(), "words": []}
                continue
            if not projects:
                continue
            for unit in sorted(projects, reverse=True):
                if unit <= 8:
                    active = unit
                    break
            for en_index, zh_index in ((0, 1), (2, 3)):
                en = cells[en_index].strip()
                zh = cells[zh_index].strip()
                if en and zh:
                    projects[active]["words"].append((en, zh))
    return projects


def docx_grade(docx_path, out_path):
    projects = docx_projects(docx_path)
    data = json.loads(out_path.read_text(encoding="utf-8"))
    for unit in range(1, 9):
        project = projects[unit]
        group = data["groups"][unit - 1]
        merge_group(group, f"Unit {unit} · {project['title']}", project["words"])
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return data


def update_manifest(root):
    manifest_path = root / "data" / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for section in manifest["sections"]:
        if section["id"] == "crest-science":
            for collection in section["collections"]:
                grade_path = root / "data" / "crest-science" / f"{collection['id']}.json"
                grade = json.loads(grade_path.read_text(encoding="utf-8"))
                collection["count"] = sum(len(group["words"]) for group in grade["groups"])
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--grade1", type=Path)
    parser.add_argument("--grade2", type=Path)
    parser.add_argument("--grade3", type=Path)
    parser.add_argument("--grade4", type=Path)
    parser.add_argument("--grade5", type=Path)
    args = parser.parse_args()

    crest = args.root / "data" / "crest-science"
    for level in range(1, 6):
        source = getattr(args, f"grade{level}")
        if source is None:
            continue
        out_path = crest / f"grade-{level}.json"
        if source.suffix.lower() == ".csv":
            csv_grade(source, out_path)
        else:
            docx_grade(source, out_path)
    update_manifest(args.root)


if __name__ == "__main__":
    main()
