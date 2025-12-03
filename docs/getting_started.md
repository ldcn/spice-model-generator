# Getting Started

## Installation

### From Source

```bash
git clone https://github. com/ldcn/spice-model-generator.git
cd spice-model-generator
pip install -e . 
```

### For Development

```bash
pip install -e ".[dev]"
pre-commit install
```

## Quick Start

### Generate Your First Op-Amp Model

```python
from spice_model_generator.models.opamp import OpAmp

# Create an LM741-style op-amp
opamp = OpAmp(
    name="LM741",
    open_loop_gain=100000,
    bandwidth=1e6,
    slew_rate=0.5e6
)

# Print the model
print(opamp)

# Generate SPICE code
print(opamp.to_spice())

# Save to file
opamp. save("LM741.lib")
```

### Using the Command Line

```bash
# Generate a basic op-amp
spice-gen opamp --name LM741 --gain 100000 --bandwidth 1e6 --output LM741.lib

# View help
spice-gen opamp --help
```

## What's Next? 

- Check out the [examples](../examples/) directory
- Read the [API Reference](api_reference.md)
- Learn about [SPICE modeling](spice_primer.md)