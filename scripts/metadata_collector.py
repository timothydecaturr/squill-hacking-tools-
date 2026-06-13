"""
metadata_collector.py

Bootstrap a metadata index for Squillive. This script fetches repository metadata (via GitHub API) or reads provided upstream URLs and builds a JSON index. It does NOT download binaries by default.

Usage examples:
  python3 metadata_collector.py --from-github org/tool-repo --out metadata.json
  python3 metadata_collector.py --from-file tools_list.csv --out metadata.json

Note: Requires GitHub token if accessing private repos or rate-limited requests.
"""

import argparse
import csv
import json
import os
import sys
import requests

GITHUB_API = "https://api.github.com"


def get_repo_release_info(owner_repo, token=None):
    headers = {}
    if token:
        headers['Authorization'] = f'token {token}'
    url = f"{GITHUB_API}/repos/{owner_repo}/releases/latest"
    r = requests.get(url, headers=headers)
    if r.status_code == 200:
        data = r.json()
        return {
            'tag_name': data.get('tag_name'),
            'published_at': data.get('published_at'),
            'assets': [{'name': a['name'], 'browser_download_url': a['browser_download_url']} for a in data.get('assets', [])]
        }
    else:
        print(f"Warning: could not fetch releases for {owner_repo}: {r.status_code}")
        return None


def read_tools_csv(path):
    tools = []
    with open(path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for r in reader:
            tools.append(r)
    return tools


def main():
    parser = argparse.ArgumentParser(description='Collect tool metadata for Squillive')
    parser.add_argument('--from-github', help='owner/repo string to fetch latest release info')
    parser.add_argument('--from-file', help='CSV file with columns: name,category,official_url,supported_os,primary_license,upstream_repo')
    parser.add_argument('--token', help='GitHub token (optional)')
    parser.add_argument('--out', default='docs/_metadata.json')
    args = parser.parse_args()

    index = []

    if args.from_github:
        info = get_repo_release_info(args.from_github, token=args.token)
        index.append({'source_repo': args.from_github, 'release_info': info})

    if args.from_file:
        tools = read_tools_csv(args.from_file)
        for t in tools:
            entry = dict(t)
            if 'upstream_repo' in t and t['upstream_repo']:
                try:
                    info = get_repo_release_info(t['upstream_repo'], token=args.token)
                    entry['release_info'] = info
                except Exception as e:
                    entry['release_info'] = None
            index.append(entry)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, 'w') as f:
        json.dump(index, f, indent=2)
    print(f"Wrote metadata index to {args.out}")


if __name__ == '__main__':
    main()
