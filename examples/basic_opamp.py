"""Basic op-amp model generation example."""

from spice_model_generator. models.opamp import OpAmp

# Create a basic LM741-like op-amp
opamp = OpAmp(
    name="LM741",
    open_loop_gain=100000,  # 100 dB
    bandwidth=1e6,  # 1 MHz
    slew_rate=0.5e6,  # 0.5 V/µs
    input_impedance=2e6,  # 2 MΩ
    output_impedance=75,  # 75 Ω
)

# Print model info
print(opamp)

# Generate SPICE code
print("\nSPICE Code:")
print("=" * 60)
print(opamp.to_spice())

# Save to file
opamp.save("LM741.lib")
print("\nModel saved to LM741. lib")