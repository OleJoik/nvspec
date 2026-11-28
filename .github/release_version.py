import os
import re
import subprocess
import uuid
from pathlib import Path

# Only stable major.minor.patch versions are released; prereleases are rejected.
SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
HEADING = re.compile(r"^## \[([^]]+)\](?: - .*)?$", re.MULTILINE)

# The first heading after Unreleased declares the version to publish.
changelog = Path("CHANGELOG.md").read_text(encoding="utf-8")
sections = list(HEADING.finditer(changelog))
if len(sections) < 2 or sections[0].group(1) != "Unreleased":
    raise SystemExit("The changelog must start with Unreleased and a release section")

version_section = sections[1]
version = version_section.group(1)
notes_end = sections[2].start() if len(sections) > 2 else len(changelog)
release_notes = changelog[version_section.end():notes_end].strip()
if not release_notes:
    raise SystemExit(f"Changelog section {version} must contain release notes")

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

# Expose the version and notes as outputs for the protected publish job.
delimiter = f"notes_{uuid.uuid4().hex}"
with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
    output.write(f"version={version}\n")
    output.write(f"notes<<{delimiter}\n{release_notes}\n{delimiter}\n")
print(f"Releasing v{version}")
