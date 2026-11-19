"""Identify copies of August PDF restoration inputs in the March incident record."""
from pathlib import Path

from .image_covers import checked, read
from .inventory import ROOT, digest, write_json
from .legacy_variants import lines, project_pin


def qualify():
    history = ROOT / 'archive/scans/1984-03/evidence/storage-migration'
    pdf = ROOT / 'archive/pdf/1984-08'
    originals = pdf / 'restoration/13-1984-08-adaptive/batch-12'
    incident = 'restoration/whole-issue-44/unrelated-invocation-incident/'
    inputs = {r['sha256']: Path(r['path']) for r in lines(history / 'legacy-inventory/files.jsonl')
              if r['path'].startswith(incident) and r['path'].endswith(('.jpg', '.png'))}
    bindings = {}
    reference = pdf / 'reference'
    for row in read(reference / 'manifest.json')['files']:
        if row['sha256'] in inputs:
            bindings[row['sha256']] = project_pin(checked(reference, row))
    for sha in inputs.keys() - bindings.keys():
        path = inputs[sha]
        for source in sorted(originals.rglob(path.name)):
            if source.parent.name == path.parent.name and digest(source) == sha:
                bindings[sha] = project_pin(source)
                break
    write_json(history / 'incident-sources.json', {sha: dict(kind='pdf-archive-input', file=source)
                                                  for sha, source in sorted(bindings.items())})
    print(f'{len(bindings)} of {len(inputs)} distinct incident images matched the August PDF archive')


if __name__ == '__main__':
    qualify()
