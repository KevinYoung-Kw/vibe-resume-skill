"""Exercise an extracted install, using only the bundled fictional candidate."""
import argparse
import json
import shutil
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile

import yaml
from lxml import etree, html

from package_skill import NAME, ROOT, TREES, build, validate


def require(ok, message):
    if not ok:
        raise ValueError(message)


def compact(text):
    return "".join(text.split())


def edit(folder, previous=None):
    # Fixture-specific edits, not a general YAML renderer.
    path = folder / "resume.html"
    if previous is None:
        raw = (root / "examples/raw.data.yaml").read_text(encoding="utf-8")
        for old, new in {
            "示例候选人": "林小样（虚构）", "某 AI 应用团队": "云页实验室",
            "某内容增长团队": "纸舟工作室", "某电商前端组": "星桥电商",
            "138-0000-0000": "000-0000-0000", "candidate@example.com": "lin@example.invalid",
            "https://example.com": "https://example.invalid",
        }.items():
            raw = raw.replace(old, new)
        data = yaml.safe_load(raw)
        extra = data["experience"].pop(2)
        doc = html.fromstring(path.read_text(encoding="utf-8"))
        doc.find(".//title").text = data["name"]
        doc.find('.//*[@class="name"]').text = data["name"]
        meta = doc.find('.//*[@class="meta"]')
        contacts = data["contacts"]
        meta.find("br").tail = contacts["phone"] + "  "
        meta.findall("span")[1].tail = "  " + contacts["email"] + "  "
        link = meta.find("a")
        link.set("href", contacts["website"])
        link.text = contacts["website"].split("//")[1]
        for node, job in zip(doc.findall('.//*[@class="role-title"]')[1:], data["experience"], strict=True):
            node.text = job["org"]
        # Do not publish placeholder photos or QR codes.
        for node in doc.xpath('//img|//*[@class="footer-note"]'):
            node.drop_tree()
        data.pop("assets", None)
        data.pop("name_en", None)
        data["notes"] = "Fictional test inventory."
        skills = doc.find('.//*[@class="body core-body"]')
        skills.clear(keep_tail=True)
        skills.attrib.update({"class": "body core-body", "data-resume-body": "", "style": "top:250.00mm;"})
        for index, skill in enumerate(data["skills"]):
            line = skill["label"] + "：" + " / ".join(skill["items"])
            if index:
                etree.SubElement(skills, "br").tail = line
            else:
                skills.text = line
        dump(folder / "raw.data.yaml", data)
        resume = deepcopy(data)
        resume["projects"] = resume["projects"][:2]
        resume.pop("campus", None)
        resume.update(layer="resume", source_raw="raw.data.yaml")
    else:
        data, resume, extra = previous
        data["experience"].append(extra)
        dump(folder / "raw.data.yaml", data)
        job = deepcopy(extra)
        item = job["items"][0]
        item["body"] = item["body"].split("未编造")[0].strip()
        resume["experience"].append(job)
        doc = html.fromstring(path.read_text(encoding="utf-8"))
        anchor = doc.find('.//*[@data-resume-section="projects"]').getprevious()
        for node in [anchor, *anchor.itersiblings()]:
            top = float(node.get("style")[4:-3])
            shift = 15 if top < 210 else 11 if top < 235 else 8
            node.set("style", f"top:{top + shift:.2f}mm;")
        title = deepcopy(doc.findall('.//*[@class="role-title"]')[-1])
        date = deepcopy(doc.findall('.//*[@class="date"]')[2])
        body = deepcopy(doc.findall('.//*[@class="body"]')[2])
        title.text, title[0].tail = job["org"], job["role"]
        date.text = job["dates"]
        body.clear(keep_tail=True)
        body.attrib.update({"class": "body", "data-resume-body": ""})
        head = html.Element("span", {"class": "subhead"})
        head.text, head.tail = item["title"], item["body"]
        body.append(head)
        for node, top in zip((title, date, body), (175, 175, 181)):
            node.set("style", f"top:{top}mm;")
            anchor.addprevious(node)
    dump(folder / "resume.data.yaml", resume)
    path.write_bytes(html.tostring(doc, encoding="utf-8", doctype="<!doctype html>"))
    return data, resume, extra


def dump(path, obj):
    path.write_text(yaml.safe_dump(obj, allow_unicode=True, sort_keys=False), encoding="utf-8")


def check(folder, template, strict=False):
    page = folder / "resume.html"
    subprocess.run(["node", scripts / "check-template-id.mjs", "--html", page,
                    "--template", template], check=True)
    cmd = [sys.executable, scripts / "export_and_qa.py", page, "--template", template]
    if strict:
        cmd.append("--strict-final")
    result = subprocess.run(cmd + options, stdout=subprocess.PIPE, timeout=120)
    (folder / "qa.json").write_bytes(result.stdout)
    report = json.loads(result.stdout)
    passed = {c["name"] for c in report["checks"] if c["passed"]}
    required = {"one page", "A4 portrait", "screenshot rendered", "pdftotext runs",
                "semantic layout metrics available", "main content bottom whitespace <= limit"}
    require(report["ok"] and required <= passed and all(c["passed"] for c in report["checks"]),
            f"Inspect {folder}/qa.json")
    result.check_returncode()
    if strict:
        pdf = subprocess.check_output(["pdftotext", "-layout", folder / "resume.pdf", "-"]).decode()
        doc = html.fromstring(page.read_text(encoding="utf-8"))
        facts = [compact(x) for x in doc.find("body").itertext() if compact(x)]
        for fact in facts:
            require(fact in compact(pdf), f"Missing PDF text: {fact}")
        return facts


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path, help="New directory outside the source trees")
    parser.add_argument("--all", action="store_true", help="Also export all stock templates")
    parser.add_argument("--chrome")
    parser.add_argument("--expected-font")
    args = parser.parse_args()
    out = args.output.resolve()
    require(not any(out.is_relative_to(ROOT / tree) for tree in TREES), "Output inside package")
    out.mkdir(parents=True)
    options = []
    if args.chrome:
        options.extend(["--chrome", args.chrome])
    if args.expected_font:
        options.extend(["--expected-font", args.expected_font])
    bundle = out / f"{NAME}.zip"
    build(bundle)
    build(out / "repeat.zip")
    require(bundle.read_bytes() == (out / "repeat.zip").read_bytes(), "Unstable ZIP")
    with ZipFile(bundle) as archive:
        archive.extractall(out / ".agents/skills")
    root = out / ".agents/skills" / NAME
    validate(root)
    for file in ("README.md", "LICENSE", "examples/raw.data.yaml", "schema/resume.schema.json",
                 "references/qa-checklist.md", "references/copy-optimize.md"):
        require((root / file).is_file(), f"Missing {file}")
    scripts = root / "scripts"
    templates = sorted((root / "assets/templates").iterdir())
    require(len(templates) == 12, "Expected 12 templates")
    for template in templates:
        for file in ("resume.html", "template-manifest.json", "assets/avatar.png",
                     "assets/qr.png", f"../../previews/{template.name}.jpg"):
            require((template / file).is_file(), f"Missing {template.name}/{file}")
    first, second = out / "round1", out / "round2"
    create = [sys.executable, scripts / "create_workspace.py", "--output"]
    subprocess.run([*create, first], check=True)
    state = edit(first)
    original = check(first, "basic-a4", True)
    second.mkdir()
    for file in ("resume.html", "template-manifest.json"):
        shutil.copy(first / file, second)
    before = deepcopy(state[1])
    _, resume, extra = edit(second, state)
    before["experience"].append(resume["experience"][-1])
    require(before == resume, "Existing resume data changed")
    updated = check(second, "basic-a4", True)
    for fact in original:
        require(updated.count(fact) >= original.count(fact), f"Lost text: {fact}")
    for row in resume["education"] + resume["experience"] + resume["projects"]:
        require(updated.count(compact(row["dates"])) == 1, f"Date mismatch: {row}")
    require(extra["org"] in updated and extra["org"] not in original, "Internship missing")
    if args.all:
        for template in templates:
            folder = out / template.name
            subprocess.run([*create, folder, "--template", template.name], check=True)
            check(folder, template.name)
    print("PASS", out)
