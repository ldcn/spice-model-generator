# API Reference

## Models

### OpAmp

```python
class OpAmp(BaseICModel)
```

Operational amplifier model generator. 

#### Parameters

- **name** (str): Model identifier
- **open_loop_gain** (float): Open-loop voltage gain in V/V.  Default: 100000
- **bandwidth** (float): Gain-bandwidth product in Hz. Default: 1e6
- **slew_rate** (float): Slew rate in V/s. Default: 1e6
- **input_impedance** (float): Input impedance in Ω. Default: 1e6
- **output_impedance** (float): Output impedance in Ω. Default: 75
- **supply_voltage_pos** (float): Positive supply in V. Default: 15
- **supply_voltage_neg** (float): Negative supply in V. Default: -15
- **input_offset_voltage** (float): Input offset in V. Default: 0. 0
- **input_bias_current** (float): Input bias current in A. Default: 80e-9
- **cmrr** (float): Common-mode rejection ratio in dB. Default: 90
- **topology** (str): 'voltage_feedback' or 'current_feedback'. Default: 'voltage_feedback'

#### Methods

##### to_spice()
```python
def to_spice() -> str
```
Generate SPICE subcircuit code.

**Returns:** String containing SPICE subcircuit

##### save()
```python
def save(filename: str) -> None
```
Save model to file.

**Parameters:**
- **filename** (str): Output file path

##### validate()
```python
def validate() -> bool
```
Validate model parameters. 

**Returns:** True if valid

**Raises:** ValueError if parameters are invalid

#### Example

```python
opamp = OpAmp(
    name="TL081",
    open_loop_gain=200000,
    bandwidth=3e6,
    slew_rate=13e6
)
opamp.save("TL081.lib")
```

---

### Comparator

```python
class Comparator(BaseICModel)
```

Comparator model generator.

#### Parameters

- **name** (str): Model identifier
- **propagation_delay** (float): Propagation delay in seconds.  Default: 1e-6
- **input_offset_voltage** (float): Input offset in V. Default: 0.001
- **input_impedance** (float): Input impedance in Ω. Default: 1e6
- **output_high** (float): High output voltage in V. Default: 5. 0
- **output_low** (float): Low output voltage in V. Default: 0.0

#### Methods

Same as OpAmp: `to_spice()`, `save()`, `validate()`

---

## Utilities

### Validators

#### validate_positive()
```python
def validate_positive(value: float, name: str) -> None
```
Validate that a value is positive.

**Raises:** ValueError if value <= 0

#### validate_range()
```python
def validate_range(value: float, name: str, min_val: float, max_val: float) -> None
```
Validate that a value is within a range.

**Raises:** ValueError if value is out of range

### Constants

- **BOLTZMANN**: Boltzmann constant (1.380649e-23 J/K)
- **ELEMENTARY_CHARGE**: Elementary charge (1.602176634e-19 C)
- **VT**: Thermal voltage at 300K (0.026 V)
- **DEFAULT_OPAMP_PARAMS**: Dictionary of default op-amp parameters