import os
import re
import subprocess
from pathlib import Path

# Only stable major.minor.patch versions are released; prereleases are rejected.
SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
HEADING = re.compile(r"^## \[([^]]+)\](?: - .*)?$", re.MULTILINE)

# The first heading after Unreleased declares the version to publish.
changelog = Path("CHANGELOG.md").read_text(encoding="utf-8")
headings = HEADING.findall(changelog)
if len(headings) < 2 or headings[0] != "Unreleased":
    raise SystemExit("The changelog must start with Unreleased and a release section")

version = headings[1]
match = SEMVER.fullmatch(version)
if match is None:
    raise SystemExit("The first release section must be stable SemVer, such as 0.1.1")

# Integer tuples compare major, then minor, then patch: (0, 10, 0) > (0, 9, 0).
current = tuple(map(int, match.groups()))

# Read all v-prefixed Git tags; the loop below keeps only strict stable SemVer tags.
tags = subprocess.run(
    ["git", "tag", "--list", "v*"],
    check=True,
    capture_output=True,
    text=True,
).stdout.splitlines()

# Keep stable tags such as v0.1.1 and convert them to tuples such as (0, 1, 1).
released = []
for tag in tags:
    match = re.fullmatch(r"v" + SEMVER.pattern, tag)
    if match is not None:
        released.append(tuple(map(int, match.groups())))

# Tuple ordering finds the newest stable tag; the changelog must advance beyond it.
latest = max(released, default=None)
if latest is not None and current <= latest:
    latest_text = ".".join(map(str, latest))
    raise SystemExit(f"Changelog version {version} must be newer than v{latest_text}")

# Expose the version as this step's output for the protected publish job.
with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
    output.write(f"version={version}\n")
print(f"Releasing v{version}")
