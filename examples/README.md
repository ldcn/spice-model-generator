# Examples

This directory contains example scripts demonstrating how to use the SPICE Model Generator.

## Running Examples

```bash
cd examples
python basic_opamp.py
python custom_opamp.py
python comparator_example.py
```

## Examples Overview

### basic_opamp.py
Demonstrates creating a simple LM741-style operational amplifier model with standard parameters.

### custom_opamp.py
Shows how to create a high-performance op-amp with custom parameters suitable for modern applications.

### comparator_example. py
Illustrates generating a comparator model with configurable propagation delay and output levels.

## Output Files

The examples will generate `. lib` files containing SPICE subcircuits that can be used in any SPICE simulator (LTspice, ngspice, PSpice, etc.). 