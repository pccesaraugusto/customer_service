# Changelog

All notable changes to this project will be documented in this file.

## [0.1.1] - 2026-02-02
### Added
- Tests and CI workflow (GitHub Actions).
- `pyproject.toml` with test extra and project metadata.
- Dockerfile for running the service.
- README updated with cURL examples and pyproject instructions.

### Fixed
- Test import path for containerized test runs.
- Added `email-validator` dependency to support `EmailStr`.

### Notes
- Pydantic v2 warnings observed; consider migrating `schemas`/`crud` to Pydantic v2 idioms (`model_dump`, `from_attributes`).


## [0.1.0] - initial
- Initial scaffold and implementation.
