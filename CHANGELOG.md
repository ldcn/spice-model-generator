# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0. html).

## [Unreleased]

## [0.1.0] - 2025-12-03

### Added
- Initial release
- OpAmp model generator with configurable parameters
- Comparator model generator
- SPICE subcircuit generation
- Command-line interface
- Comprehensive test suite
- Documentation and examples
- CI/CD pipeline with GitHub Actions

### Features
- Support for voltage feedback and current feedback op-amp topologies
- Configurable parameters: gain, bandwidth, slew rate, impedances
- Input offset voltage and bias current modeling
- Output voltage limiting based on supply rails
- Frequency-dependent gain (dominant pole model)
- Parameter validation
- Export to . lib/. subckt files

[Unreleased]: https://github.com/ldcn/spice-model-generator/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/ldcn/spice-model-generator/releases/tag/v0. 1.0