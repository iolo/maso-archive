"""Recover historical compiled helpers and CD comparison inputs from preserved sources."""
from functools import lru_cache
import importlib.util
from importlib._bootstrap_external import _code_to_hash_pyc, _code_to_timestamp_pyc
from pathlib import Path
from tempfile import TemporaryDirectory

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT, digest


CATALOG = ROOT / 'metadata/catalog/pdf-restoration/storage-migration/implementation-files.json'


@lru_cache(maxsize=1)
def records(revision):
    return read(CATALOG)


def source_for(volume, sha):
    if not CATALOG.is_file():
        return None
    return records(CATALOG.stat().st_mtime_ns).get(volume.name, {}).get(sha)


def recover(volume, sha, *, output_root=None):
    record = source_for(volume, sha)
    if record is None:
        return None
    if 'file' in record:
        return checked(ROOT, record['file'])
    if output_root is None:
        output_root = ROOT / 'work/pdf-storage-migration' / volume.name / 'implementation'
    if 'lock_contents' in record:
        raw = record['lock_contents'].encode('ascii')
        target = safe_path(output_root, sha)
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.is_file() or digest(target) != sha:
            with TemporaryDirectory(dir=target.parent) as temp:
                staged = Path(temp) / 'lock'
                staged.write_bytes(raw)
                if digest(staged) != sha:
                    raise ValueError('Historical lock contents differ')
                staged.replace(target)
        return target
    header = bytes.fromhex(record['header'])
    if len(header) != 16 or header[:4] != importlib.util.MAGIC_NUMBER:
        raise ValueError('A matching Python bytecode version is required')
    source = checked(volume, record['source'])
    target = safe_path(output_root, sha + '.pyc')
    if target.is_file() and digest(target) == sha:
        return target
    target.parent.mkdir(parents=True, exist_ok=True)
    code = compile(source.read_bytes(), record['compiled_filename'], 'exec', dont_inherit=True, optimize=0)
    # marshal's reference flags depend on the code object's live references.
    # Keep the same ownership as the compiler that wrote the archived pyc.
    compile_args = (code,)
    with TemporaryDirectory(dir=target.parent) as temp:
        output = Path(temp) / 'bytecode'
        flags = int.from_bytes(header[4:8], 'little')
        if flags & 1:
            raw = _code_to_hash_pyc(*compile_args, header[8:16], checked=bool(flags & 2))
        else:
            raw = _code_to_timestamp_pyc(*compile_args, int.from_bytes(header[8:12], 'little'),
                                         int.from_bytes(header[12:16], 'little'))
        output.write_bytes(raw)
        if digest(output) != sha:
            raise ValueError('Recompiled historical helper differs from its accepted bytes')
        output.replace(target)
    return target
