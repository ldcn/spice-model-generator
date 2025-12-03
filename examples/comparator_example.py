"""Comparator model generation example."""

from spice_model_generator.models.comparator import Comparator

# Create a fast comparator model
comparator = Comparator(
    name="FastComp",
    propagation_delay=10e-9,  # 10 ns
    input_offset_voltage=0.002,  # 2 mV
    input_impedance=10e6,  # 10 MΩ
    output_high=5.0,  # 5V logic high
    output_low=0. 0,  # 0V logic low
)

print("Fast Comparator Model")
print("=" * 60)
print(f"Name: {comparator.name}")
print(f"Propagation Delay: {comparator.propagation_delay*1e9:.1f} ns")
print(f"Input Offset: {comparator.input_offset_voltage*1000:.1f} mV")
print(f"Output Levels: {comparator.output_low}V / {comparator.output_high}V")

# Generate SPICE code
spice_code = comparator.to_spice()
print("\nGenerated SPICE Code:")
print("=" * 60)
print(spice_code)

# Save to file
comparator.save("FastComp.lib")
print("Model saved to FastComp.lib")