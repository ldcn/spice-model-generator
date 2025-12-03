"""Custom high-performance op-amp example."""

from spice_model_generator. models.opamp import OpAmp

# Create a modern high-speed op-amp
opamp = OpAmp(
    name="HighSpeed_OpAmp",
    open_loop_gain=200000,  # 106 dB
    bandwidth=10e6,  # 10 MHz GBW
    slew_rate=50e6,  # 50 V/µs
    input_impedance=100e6,  # 100 MΩ (FET input)
    output_impedance=50,  # 50 Ω
    supply_voltage_pos=12,
    supply_voltage_neg=-12,
    input_offset_voltage=0.0001,  # 0.1 mV
    input_bias_current=1e-12,  # 1 pA (FET input)
    cmrr=110,  # 110 dB
    topology="voltage_feedback"
)

print("High-Performance Op-Amp Model")
print("=" * 60)
print(opamp)

# Generate and save
spice_code = opamp.to_spice()
opamp. save("HighSpeed_OpAmp.lib")

print("\nSPICE subcircuit saved to HighSpeed_OpAmp.lib")
print("\nUsage in your SPICE netlist:")
print(". include HighSpeed_OpAmp.lib")
print("X1 inp inn vcc vee out HighSpeed_OpAmp")