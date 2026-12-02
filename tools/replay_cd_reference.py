"""Rebuild the selected CD2 or CD3 reference, including its historical evidence."""
import argparse
import json
from pathlib import Path
import re
import tempfile

from tools import build_cd2_reference as cd2, build_cd3_reference as cd3
from tools.map_cd1_topic import ROOT, require
from tools.preserved_output import prepare_output, publish_tree


def replay_cd2(stage, recipe):
    queue, probe, disc, rtf = cd2.load()
    observation = recipe["conversion"]
    name = observation["name"]
    source = cd2.checked(cd2.PROBE / name, probe[name])
    preview, status, note = cd2.convert_media(source, name)
    require(cd2.digest(source) == observation["original_sha256"] and
            preview is None and status == observation["status"] == "deferred",
            "CD2 historical conversion source or outcome differs")
    # ImageMagick embeds C source line numbers in its diagnostic.
    location = r"(@ error/[^\n]+/)\d+\.$"
    require(re.sub(location, r"\1.", note, flags=re.MULTILINE) ==
            re.sub(location, r"\1.", observation["note"], flags=re.MULTILINE),
            "CD2 conversion failure differs from the recorded observation")

    def convert(raw, resource):
        if resource == name and raw == source:
            return None, status, observation["note"]
        return cd2.convert_media(raw, resource)

    for group in cd2.ISSUES:
        cd2.build_issue(group, queue, probe, disc, rtf, output=stage,
                        converter=convert if group == recipe["group"] else cd2.convert_media)
    cd2.finalize(queue, rtf, probe, output=stage)


def replay_cd3(stage, recipe):
    _, queue, probe, disc, rtf, queue_hash = cd3.load()
    # The selected manifest includes the earlier document-tail rendering.
    # Native group and supplement indexes still use the reviewed classification.
    evidence = ROOT / "archive/cd3/evidence/earlier-classifications/topic-0859"
    for name in ("blocks.json", "index.html", "text.txt"):
        raw = cd3.checked(evidence / name, recipe["earlier_supplement_files"][name])
        cd3.put(stage, "supplements/topic-0859/" + name, raw)
    groups = sorted({t["group"] for t in queue["topics"] if t["role"] == "article_candidate"})
    for group in groups:
        cd3.build_group(group, queue, probe, disc, rtf, queue_hash, output=stage)
    cd3.finalize(queue, probe, rtf, queue_hash, output=stage)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("disc", choices=("cd2", "cd3"))
    parser.add_argument("--output", type=Path, help="Fresh destination, defaults to the disc's reference directory")
    args = parser.parse_args()
    catalog = ROOT / "metadata/catalog/preservation"
    recipe = json.loads((catalog / "cd-reference-replay.json").read_bytes())[args.disc]
    selected = json.loads((catalog / f"{args.disc}-readable-reference.json").read_bytes())
    output = prepare_output(args.output or ROOT / "archive" / args.disc / "reference")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as scratch:
        stage = Path(scratch) / "reference"
        if args.disc == "cd2":
            replay_cd2(stage, recipe)
            expected = selected["output_manifest_sha256"]
        else:
            replay_cd3(stage, recipe)
            expected = selected["output_manifest"]["sha256"]
        require(cd2.digest((stage / "manifest.json").read_bytes()) == expected,
                "Rebuilt manifest differs from the selected reference")
        publish_tree(stage, output)
    print(f"Rebuilt selected {args.disc.upper()} reference {expected} at {output}")


if __name__ == "__main__":
    main()
