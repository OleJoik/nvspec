# nvspec TODO

## Package and publishing

- [x] Copy this directory to a standalone Git repository.
- [x] Keep `lua/nvspec`, `bin/nvspec`, and tests self-contained.
- [x] Depend at runtime only on Neovim APIs and the standard shell; require no plugins.
- [x] Add an initial README with CLI usage and test instructions.
- [x] Document Python 3 as a development-only test dependency.
- [ ] Document the minimum supported Neovim version.
- [x] Add a license.
- [x] Add a `.gitignore` for Python and other generated files.
- [ ] Add CI that runs the Python unittest suite.
- [ ] Confirm `bin/nvspec` is executable in Git.
- [x] Document exit statuses 0, 1, and 2.
- [ ] Decide versioning and release-tag policy.

## Native installation

- [ ] Install from a local Git URL with `vim.pack.add({ { src = "file:///absolute/path/to/nvspec" } })`.
- [ ] Verify `require("nvspec")` from a clean config with no plugin manager.
- [ ] Also test a classic install under `pack/*/start/nvspec`.
- [ ] Decide how users invoke the CLI, since package installation does not add `bin/` to `PATH`.
- [ ] Document supported installation methods in the README.
- [ ] Add contribution and development instructions.

## Reliability and reporting

- [ ] Isolate XDG data, state, cache, config, and working directories per run.
- [ ] Add tracebacks for test failures.
- [ ] Protect and report spec discovery and loading failures.
- [ ] Restore suite state reliably when `describe` callbacks fail.
- [ ] Add reliable cleanup hooks.
- [ ] Define structured runner events.
- [ ] Build terminal output as a reporter over structured events.
- [ ] Add a newline-delimited JSON reporter for future UI integration.

## Testing

- [x] Test passing, failing, and empty-run exit statuses.
- [x] Test matching and unmatched filters and nested suites.
- [x] Test recursive, suffix-based, and deterministic discovery.
- [x] Test registry replacement and consumption in one Neovim process.
- [ ] Test literal filter characters.
- [ ] Test filter state reset between discoveries.
- [ ] Test the default `tests` directory.
- [ ] Test project-local Lua module imports.
- [ ] Test paths containing spaces.
- [ ] Test captured output contains no ANSI escapes.
- [ ] Test spec-load and syntax errors.
- [ ] Test clean package loading and installation methods.
- [ ] Test launcher invocation through a symlink.
