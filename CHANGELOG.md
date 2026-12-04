# Changelog

All notable changes to nvspec are documented in this file.

## [Unreleased]

## [0.1.4]

### Fixed

- Force-stop the Neovim child process when the nvspec launcher receives an interrupt or termination signal, even when a test blocks Neovim's event loop.

## [0.1.3]

### Changed

- React to C-c when running long tests

## [0.1.2]

### Changed

- Prepare release notes in the readable Python helper instead of parsing them with shell tools in the publish job.

## [0.1.1]

### Changed

- Derive release versions and GitHub Release notes from this changelog.
- Document the protected maintainer release process.

### Fixed

- Specify the repository explicitly when publishing from the isolated release job.

## [0.1.0]

### Added

- Dependency-free test runner for Neovim Lua code.
- Nested test suites with passing and failing test reporting.
- Recursive, deterministic `_spec.lua` file discovery.
- Literal test-name filtering.
- Exit statuses for passing, failing, and empty runs.
- Python unittest coverage for the command-line runner.
- Read-only pull-request CI and a protected manual release workflow.
