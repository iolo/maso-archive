"""Regenerate the synthetic data-only checkpoint using its recorded test fixture."""
from pathlib import Path
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

from .inventory import ROOT


def generate(output):
    output.mkdir(parents=True, exist_ok=True)
    # This commit introduced the fixture and its data-only package exporter.
    with TemporaryDirectory(dir=output.parent) as name:
        checkout = Path(name)
        archive = checkout / 'fixture-source.tar'
        with archive.open('wb') as stream:
            subprocess.run(['git', 'archive', '632684b2', 'tools', 'tests', 'src', 'schemas', 'examples'],
                           cwd=ROOT, stdout=stream, check=True)
        with tarfile.open(archive) as tar:
            tar.extractall(checkout, filter='data')
        program = """
import sys
from pathlib import Path
sys.path[:0] = ['tests', 'src', '.']
from test_pdf_issue import PDFIssueTests
from tools.pdf_restore.issue import export
base = Path(sys.argv[1])
fixture = base / 'fixture'
fixture.mkdir()
catalog, ledger, _, _ = PDFIssueTests().fixture(fixture)
for name in ('sample-issue', 'sample-issue-repeat'):
    export(ledger, catalog, base / name, fixture)
"""
        subprocess.run([sys.executable, '-B', '-c', program, str(output.resolve())], cwd=checkout, check=True)
