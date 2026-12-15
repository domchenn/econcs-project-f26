"""Fetch the missing public inputs into Level 1 only, with pinned revisions.

Run explicitly with Python when network access is available. The existing
project's data and results are never written to by this script.
"""

import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote

LEVEL = Path(__file__).resolve().parents[1]
RAW = LEVEL / "data" / "raw"

# These commits identify the downloaded snapshots. Pinning them keeps future
# runs reproducible even if the upstream default branches change.
REVISIONS = {
    "piblop/nba-history-explorer": "82d835cac6f6280d88fef54a524aac470ca1c16a",
    "ismayc/draft-potential-by-team": "e034da48b00c685aba39468b63d2e6363d350fa2",
    "sumitrodatta/bball-reference-datasets": "2193619c0ebb671b8a3ce495edfbeaa666726e5c",
}
SOURCES = {
    "piblop/nba-history-explorer": {"nba_games.csv": "data/nba_games.csv"},
    "ismayc/draft-potential-by-team": {"lottery.csv": "data/lottery.csv"},
    "sumitrodatta/bball-reference-datasets": {
        "draft_history.csv": "Data/Draft Pick History.csv",
        "player_advanced.csv": "Data/Advanced.csv",
    },
}


def fetch(url):
    request = Request(url, headers={"User-Agent": "econcs-level1-research"})
    with urlopen(request, timeout=120) as response:
        return response.read()


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    manifest = []
    for repo, files in SOURCES.items():
        commit = REVISIONS[repo]
        for local_name, upstream_path in files.items():
            url = f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(upstream_path)}"
            content = fetch(url)
            # A failed download raises before an existing local file is replaced.
            (RAW / local_name).write_bytes(content)
            manifest.append({"file": local_name, "url": url, "commit": commit,
                             "sha256": hashlib.sha256(content).hexdigest()})
            print(f"Downloaded {local_name} ({len(content)} bytes)")
    (RAW / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
