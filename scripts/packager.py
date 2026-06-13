"""
packager.py

Safe packaging script template for Squillive. This script DOES download files when requested; it is intended to be run locally by you. It will:
 - read a metadata JSON file with tool entries and upstream URLs
 - download release assets from the specified URL
 - validate SHA256 if checksum is provided
 - generate an archive and manifest

USAGE (example):
  python3 packager.py --metadata docs/_metadata.json --out artifacts/squillive-pack.zip --confirm

Important safety flags:
  --dry-run : do everything but don't download files
  --require-confirm : require --confirm flag to actually download

You are responsible for upstream license compliance and for scanning artifacts before public distribution.
"""

import argparse
import json
import os
import shutil
import hashlib
import requests
from urllib.parse import urlparse


def sha256_of_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()


def safe_download(url, dest, session=None):
    session = session or requests.Session()
    r = session.get(url, stream=True, timeout=60)
    r.raise_for_status()
    with open(dest, 'wb') as f:
        for chunk in r.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
    return dest


def build_package(metadata_path, out_path, work_dir='build', dry_run=False, confirm=False):
    with open(metadata_path) as f:
        metadata = json.load(f)

    os.makedirs(work_dir, exist_ok=True)
    session = requests.Session()
    downloaded = []

    for entry in metadata:
        assets = entry.get('release_info', {}).get('assets') if entry.get('release_info') else []
        for a in assets or []:
            url = a.get('browser_download_url')
            if not url:
                continue
            filename = os.path.basename(urlparse(url).path)
            dest = os.path.join(work_dir, filename)
            print(f"Preparing asset {filename} from {url}")
            if dry_run:
                print("Dry run: skipping download")
                continue
            if not confirm:
                raise SystemExit("Refusing to download: requires --confirm flag")
            print(f"Downloading {url} to {dest} ...")
            safe_download(url, dest, session=session)
            downloaded.append({'path': dest, 'source': url})
            # checksum validation if provided in metadata (optional)
            expected = a.get('checksum') or entry.get('checksum')
            if expected:
                actual = sha256_of_file(dest)
                if actual.lower() != expected.lower():
                    raise SystemExit(f"Checksum mismatch for {dest}: {actual} != {expected}")

    # create manifest
    manifest = {'files': []}
    for d in downloaded:
        manifest['files'].append({'path': d['path'], 'sha256': sha256_of_file(d['path']), 'source': d['source']})

    manifest_path = os.path.join(work_dir, 'manifest.json')
    with open(manifest_path, 'w') as mf:
        json.dump(manifest, mf, indent=2)

    # create zip
    print(f"Creating archive {out_path} ...")
    shutil.make_archive(out_path.replace('.zip',''), 'zip', work_dir)
    print("Archive created. Please scan it with AV and review licenses before publishing.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--metadata', required=True, help='Path to metadata JSON')
    parser.add_argument('--out', required=True, help='Output zip path (e.g. artifacts/squillive-pack.zip)')
    parser.add_argument('--work-dir', default='build')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--confirm', action='store_true', help='Confirm that you want to download upstream assets')
    args = parser.parse_args()
    build_package(args.metadata, args.out, work_dir=args.work_dir, dry_run=args.dry_run, confirm=args.confirm)
