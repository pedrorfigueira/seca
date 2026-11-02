# Changelog

## v1.0.0 — 2026-08-29

- First release version

## v1.1.0 — 2026-10-09

### Added
- Propagated uncertainties from the solar reference values in the asteroseismic scaling relations.
- Diagnostic warning for stars classified as MS by nu_max and RGB by Delta nu, potentially indicating a positive offset in the input stellar mass.
- Option to select the reference transition-frequency calibration.

### Changed
- Moved the seismic-parameter uncertainty calculations to `scaling.py`.

## v1.2.0 — 2026-11-02

### Added
- Added configurable SIMBAD mirror selection through the package configuration.
- Added an explicit SIMBAD query timeout to improve robustness against unresponsive servers.