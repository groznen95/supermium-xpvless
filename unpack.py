#!/usr/bin/env python3
"""Verify the tracked source archive and extract into a fresh directory."""
import hashlib
import pathlib
import shutil
import stat
import tempfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
ARCHIVE = 'supermium-xpvless-source-overlay.zip'
SOURCE = 'supermium-xpvless'


def unpack(root=ROOT):
    root = pathlib.Path(root).resolve()
    archive = root / ARCHIVE
    checksum = (root / ARCHIVE.replace('.zip', '.sha256')).read_text().split()
    if len(checksum) != 2 or checksum[1] != ARCHIVE:
        raise ValueError('invalid source checksum file')
    if hashlib.sha256(archive.read_bytes()).hexdigest() != checksum[0]:
        raise ValueError('source archive SHA-256 mismatch')
    destination = root / SOURCE
    if destination.exists() or destination.is_symlink():
        raise ValueError('source destination exists; refusing to overwrite it')
    temporary = pathlib.Path(tempfile.mkdtemp(prefix='.xpvless-unpack-', dir=root))
    try:
        with zipfile.ZipFile(archive) as source:
            if sum(entry.file_size for entry in source.infolist()) > 100 * 1024 ** 2:
                raise ValueError('source archive is unexpectedly large')
            for entry in source.infolist():
                path = pathlib.PurePosixPath(entry.filename)
                if (path.is_absolute() or '..' in path.parts or not path.parts or
                    path.parts[0] != SOURCE or ':' in entry.filename or '\\' in entry.filename or
                    stat.S_ISLNK(entry.external_attr >> 16)):
                    raise ValueError('unsafe source archive entry')
            source.extractall(temporary)
        (temporary / SOURCE).rename(destination)
    finally:
        shutil.rmtree(temporary)
    return destination


if __name__ == '__main__':
    print('Verified and unpacked:', unpack())
