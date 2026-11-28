# nvspec

nvspec is a small, dependency-free test runner for Neovim Lua code.

## Requirements

- Neovim with `-l`, `vim.fs`, and `vim.uv` support
- Python 3 to run the development test suite

The minimum supported Neovim version has not yet been finalized.

## Usage

Run specs from the default `tests` directory:

```sh
bin/nvspec
```

Pass a directory and an optional literal test-name filter:

```sh
bin/nvspec path/to/specs "suite > test"
```

Spec files must end in `_spec.lua`.

## Running the tests

From the repository root, run:

```sh
python3 -m unittest
```
