import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NVSPEC = ROOT / "bin" / "nvspec"


def run_command(command, *, cwd=None):
    return subprocess.run(
        [str(argument) for argument in command],
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )


@contextmanager
def tempfiles(files):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        for relative_name, contents in files.items():
            path = root / relative_name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")
        yield root


def run_nvspec(directory, *arguments):
    return run_command([NVSPEC, directory, *arguments])
