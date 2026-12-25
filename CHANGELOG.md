# Changelog

## [1.0.12] - 2026-12-25
### Added
- `get_max_generation()` returns the furthest back generation for the home person, or for a specific person by ID, counting that person as generation 1
- `GedcomFile.get_pedigree()` now accepts `max_generations` (default 10), the number of generations of ancestors to include

## [1.0.11] - 2026-12-25
### Added
- `get_person_list()` now accepts `mark_living=True`, which adds a boolean `Living` column. People who cannot be shown to be deceased are marked as living. Output is unchanged without it.

## [1.0.10] - 2026-08-01
### Added
- `get_pedigree()` now includes an `Ahnentafel` column alongside `Position`, giving the standard Ahnentafel number in addition to the existing position label (`HP`, `P1`/`P2`, `GP1`-`GP4`, etc.)
### Changed
- `get_person_list()` and `save_person_list_to_csv()` now accept `extended` and `marriages` parameters, replacing the separate `get_person_extended()` and `get_person_list_with_marriages()` functions
- `extended=True` adds suffix and gender columns
- `marriages=True` adds numbered spouse, marriage date, and family ID columns
- `Family N ID` added to marriage columns
- Person ID, Father ID, and Mother ID are always ordered after person/extended fields and before marriage columns

## [1.0.7] - 2026-03-29
### Changed
- Performance improvements

## [1.0.6] - 2025-09-19
### Changed
- Add parents to the person list to give context
- Move the IDs to the end of the spreadsheets

## [1.0.5] - 2025-08-11
### Changed
- Add analytics functions for pedigree
- Fix errors when there are duplicates in the pedigree

## [1.0.4] - 2025-08-03
### Changed
- Change project name to use an underscore instead of a hyphen
- to comply with the latest PEP standards

## [1.0.3] - 2025-08-02
### Added
- Added pedigree functions

### Changed
- Allow simpler calling without instantiating the parser object

## [1.0.2] - 2025-07-28
### Added
- Add unit tests
- Add toml file to supplement setup.py

## [1.0.0] - 2025-07-14
### Added
- Complete rewrite as simplified GEDCOM parser
- `get_person_list()` method for extracting basic person data
- `get_person_sources()` method for person-source relationships
- Streamlined API focused on two main use cases

### Changed
- Simplified from full GEDCOM library to focused data extraction tool
- New class structure with cleaner API

### Note
This version is a complete rewrite derived from the original python-gedcom library.