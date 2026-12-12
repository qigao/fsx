"""Embed the exact benchmark source digest for the measurement report."""
import hashlib
from pathlib import Path
import sys

source, header = map(Path, sys.argv[1:])
digest = hashlib.sha256(source.read_bytes()).hexdigest()
header.write_text(f'#define FSX_TEST_SOURCE_SHA256 "{digest}"\n', encoding='ascii')
