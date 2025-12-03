# SPICE Model Generator

A Python library for generating SPICE models for operational amplifiers (op-amps) and other analog IC components.

## Features

- 🎯 Generate SPICE models for various analog ICs
- ⚡ Support for op-amps, comparators, and more
- 🛠️ Customizable parameters (gain, bandwidth, slew rate, etc.)
- 📝 Export to standard SPICE formats (. lib, .subckt)
- 🖥️ Command-line interface for quick model generation
- 🧪 Comprehensive test suite

## Installation

```bash
pip install -e .
```

For development:

```bash
pip install -e ".[dev]"
```

## Quick Start

### Python API

```python
from spice_model_generator.models.opamp import OpAmp

# Create an op-amp model
opamp = OpAmp(
    name="LM741",
    open_loop_gain=100000,  # 100 dB
    bandwidth=1e6,  # 1 MHz
    slew_rate=0.5e6,  # 0.5 V/µs
    input_impedance=2e6,  # 2 MΩ
    output_impedance=75  # 75 Ω
)

# Generate SPICE subcircuit
spice_code = opamp.to_spice()
print(spice_code)

# Save to file
opamp.save("LM741.lib")
```

### Command Line

```bash
# Generate a basic op-amp model
spice-gen opamp --name LM741 --gain 100000 --bandwidth 1e6 --output LM741.lib

# Generate with custom parameters
spice-gen opamp --name TL081 --gain 200000 --bandwidth 3e6 --slew-rate 13e6
```

## Documentation

- [Getting Started](docs/getting_started. md)
- [API Reference](docs/api_reference.md)
- [SPICE Primer](docs/spice_primer.md)
- [Examples](examples/)

## Development

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black src tests

# Lint
flake8 src tests

# Type check
mypy src
```

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING. md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE) for details.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history.
```