"""Select the native validation rules used by the original PDF restoration."""
from contextlib import ExitStack, contextmanager
from contextvars import ContextVar
from importlib.util import module_from_spec, spec_from_file_location
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

from .inventory import ROOT, digest, pin

_ACTIVE = ContextVar('pdf_validation_volume', default=None)


# Original closeout programs selected by the completed restorations.
_CLOSEOUT = {
    '1985-03': ('batch-72', {
        'assembly_dispatch.py': 'cc22e7992630e1602405428f384a0793014b5c3dd7d01c60ef66c8b838648a30',
    }),
    '1985-10': ('issue-accounting-03', {
        'assembly_dispatch.py': '6b96b44552ac7e88635f1c95846abcffa57ac2059f450e25ec04afdc0f473e08',
    }),
    '1985-11': ('issue-closeout-01', {
        'assembly_dispatch.py': '45db28b07ec23a8fbe737e5ba990d53139e80be2f0d299396b8949fcf87c9edd',
        'issue_adapter.py': '0b396cf6aa74840d8f41b056c38211b772455650d78f2a9e403d44d02465dbfc',
    }),
    '1988-01': ('issue-closeout-01', {
        'assembly_dispatch.py': '33d1a9f0c3828d881216d065b8475621e34acd7c4d391e8e47188a0390acd5cb',
        'issue_adapter.py': '63db7cc9f76dd4e932668260c4393d46737c3e718f2797a54d9a0c6565cc51c1',
    }),
    '1991-08': ('issue-closeout-01', {
        'assembly_dispatch.py': '47a1b83fe6028f574a6059c5229c0be91bce9366af61a5ff42dd310ecda044d2',
    }),
    '1991-09': ('issue-closeout-01', {
        'assembly_dispatch.py': '8efaceaf06efb9eb370b1c3771633c837871d24295cfe6196d0fb5ef81e979af',
    }),
    '1992-12': ('issue-closeout-01', {
        'assembly_dispatch.py': '0db1c33e166166f5a286fb5a07155bfde4e73f606025b0327dc5c9eae48567da',
        'issue_adapter_r03.py': '099569f54eeb82f37598018a17071426a678c3b9b20ee65a7a734d7aae23eb4c',
    }),
    '1993-03': ('issue-closeout-01', {
        'assembly_dispatch.py': 'f9bf70ec6755d3ea762cd37972779aa9c0c70d78cb7479a8ec1d6fb00a131ef0',
        'issue_adapter.py': 'ccf69635181e9af44b91909ae0b333ca0ce9347458698200a01cbd38724beb49',
    }),
    '1995-03': ('issue-closeout-01', {
        'assembly_dispatch.py': '1b3e7183ef4b08bf0c8f2b621ed2fb1b946999d74c19d719c4656b58b4e738b6',
        'issue_adapter.py': 'f151382591577fb2ecc4fcf259ae6f5d9e5bbe6a0d4514d3ef17394bdb0fdda5',
    }),
    '1995-07': ('issue-closeout-01', {
        'assembly_dispatch.py': '381f12f7b88db749a37bb449c1281baa7e1489c3caa5ed7ea27cb01aad0f9365',
        'issue_adapter.py': '1378ecf8c83aab7543da87d31be9f19c72ce1075b723acd6c6e44e9687990518',
    }),
}


# These closeouts pin the historical implementation or the historical TOC.
_REVISIONS = {
    '1988-01': '2f641e8121a8f46876d9a3840bb942d561a881c5',
    '1991-08': 'a187ab04d78220835cdaa7e23910f6868802ac03',
    '1991-09': 'c1f478ce7724ea8f5a3ccfe81ef4896d3b9cc969',
    '1992-12': '063fefe49a344bb706f3898a78c3cd5becc524d0',
    '1993-03': '836992d505d2d67572e9d5927374946ee3f72164',
    '1995-03': 'a5829d1fd5a496a55aa22f1cac3a8c868e56ce21',
    '1995-07': 'd1c45df15dfb00001f73ca6fb15e0f640adc35a4',
}


def historical_check(volume):
    """Run the original native validator against the selected, existing package."""
    from .issue import inventory
    date = volume.name
    revision = _REVISIONS[date]
    folder, modules = _CLOSEOUT[date]
    receipt = ROOT / 'metadata/catalog/pdf-restoration/storage-migration' / date / 'original-closeout.json'
    original = volume / 'reference'
    manifest = json.loads((original / 'manifest.json').read_bytes())
    identity = dict(volume=date, revision=revision, native_manifest=pin(original, 'manifest.json'),
                    validators=modules, counts=manifest['counts'])
    if receipt.exists():
        if json.loads(receipt.read_bytes()) != identity or inventory(original) != manifest['files']:
            raise ValueError('Original volume changed after historical validation')
        return manifest
    scratch = ROOT / 'work/pdf-storage-migration' / date
    scratch.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=scratch) as temp:
        checkout = Path(temp)
        raw = subprocess.check_output(['git','archive',revision,'tools','src','schemas','TOC.md'], cwd=ROOT)
        with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
            archive.extractall(checkout, filter='data')
        # Only the historical checker reads these hard links. All Python bytecode writes are disabled.
        inputs = [volume, ROOT / 'maso-pdf', ROOT / 'covers']
        shared = ROOT / 'archive/pdf/shared/restoration'
        inputs.extend(shared.glob('inventory*'))
        if date == '1988-01':
            inputs.append(ROOT / 'archive/pdf/shared/packages/6b-turbo-pascal')
        for source in inputs:
            target = checkout / source.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(['cp','-al',source,target],check=True)
        module_dir = checkout / volume.relative_to(ROOT) / 'restoration' / folder
        for filename, sha in modules.items():
            if digest(module_dir / filename) != sha:
                raise ValueError(f'Original volume validator changed: {filename}')
        script = """from contextlib import ExitStack
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import sys
from tools.pdf_restore import issue
with ExitStack() as stack:
    for source in map(Path,sys.argv[2:]):
        spec=spec_from_file_location(source.stem,source)
        mod=module_from_spec(spec)
        spec.loader.exec_module(mod)
        stack.enter_context(mod.installed())
    issue.check_export(Path(sys.argv[1]))
"""
        subprocess.run([sys.executable,'-B','-c',script,checkout / original.relative_to(ROOT),
                        *[module_dir / name for name in modules]], cwd=checkout,
                       env={**os.environ,'PYTHONPATH':os.pathsep.join([str(checkout),str(checkout/'src')])},check=True)
    from .batch import atomic_json
    receipt.parent.mkdir(parents=True, exist_ok=True)
    atomic_json(receipt, identity)
    return manifest


def check_original(volume, original):
    if volume.name in _REVISIONS:
        if original != volume / 'reference':
            raise ValueError('Unexpected historical native volume path')
        return historical_check(volume)
    from .issue import check_export
    return check_export(original)


def needs_projection_proof(date):
    return date in _CLOSEOUT or date in {'1984-08', '1985-02'}


@contextmanager
def validation(date):
    if _ACTIVE.get() == date:
        yield
        return
    token = _ACTIVE.set(date)
    previous_bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        if date == '1984-08':
            from tools.reading_room.volunteer import install_adapters
            from . import assemble, assembly_regional
            previous = assemble.project, assembly_regional.check_intervening
            try:
                install_adapters()
                yield
            finally:
                assemble.project, assembly_regional.check_intervening = previous
        elif date == '1984-12':
            from .design_literal_assembly import installed
            with installed():
                yield
        elif date == '1985-02':
            from tools.reading_room.volunteer import load_february_dispatcher
            with load_february_dispatcher().installed():
                yield
        elif date in _CLOSEOUT and date not in _REVISIONS:
            folder, modules = _CLOSEOUT[date]
            directory = ROOT / 'archive/pdf' / date / 'restoration' / folder
            with ExitStack() as stack:
                for filename, expected in modules.items():
                    source = directory / filename
                    if digest(source) != expected:
                        raise ValueError(f'Original volume validator changed: {source}')
                    spec = spec_from_file_location(f'closeout_{date}_{source.stem}', source)
                    module = module_from_spec(spec)
                    spec.loader.exec_module(module)
                    stack.enter_context(module.installed())
                yield
        else:
            yield
    finally:
        sys.dont_write_bytecode = previous_bytecode
        _ACTIVE.reset(token)
