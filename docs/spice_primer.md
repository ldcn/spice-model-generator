# SPICE Modeling Primer

## What is SPICE? 

SPICE (Simulation Program with Integrated Circuit Emphasis) is a circuit simulation tool used to analyze electronic circuits. 

## Subcircuits

A subcircuit is a reusable component definition:

```spice
. SUBCKT OpAmp IN+ IN- VCC VEE OUT
* Circuit elements here
. ENDS OpAmp
```

### Pin Order
The pin order is defined in the . SUBCKT line and must be matched when using the subcircuit.

## Basic Elements

- **R**: Resistor - `R1 node1 node2 1k`
- **C**: Capacitor - `C1 node1 node2 10u`
- **V**: Voltage source - `V1 node1 node2 5`
- **I**: Current source - `I1 node1 node2 1m`
- **E**: Voltage-controlled voltage source - `EGAIN out 0 in 0 1000`

## Behavioral Sources

VALUE expressions allow complex behaviors:

```spice
* Limiter
ELIMIT out 0 VALUE={LIMIT(V(in), -5, 5)}

* Conditional
ECOMP out 0 VALUE={IF(V(in+) > V(in-), 5, 0)}
```

## Using Generated Models

After generating a model with this tool:

1. Include the . lib file in your circuit:
   ```spice
   . include LM741.lib
   ```

2.  Instantiate the subcircuit:
   ```spice
   X1 input_plus input_minus vcc vee output LM741
   ```

3.  Run your simulation! 

## Tips

- Node 0 is always ground
- Use descriptive node names
- Add comments with `*`
- Check your simulator's documentation for supported functions