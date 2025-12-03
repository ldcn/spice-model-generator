"""Command-line interface for SPICE model generator."""

import argparse
import sys
from typing import Optional
from spice_model_generator.models. opamp import OpAmp
from spice_model_generator.models.comparator import Comparator


def main(argv: Optional[list] = None) -> int:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Generate SPICE models for analog IC components"
    )
    subparsers = parser.add_subparsers(dest="command", help="Component type")

    # Op-amp command
    opamp_parser = subparsers.add_parser("opamp", help="Generate op-amp model")
    opamp_parser.add_argument("--name", required=True, help="Model name")
    opamp_parser.add_argument("--gain", type=float, default=100000, help="Open-loop gain")
    opamp_parser.add_argument("--bandwidth", type=float, default=1e6, help="Bandwidth (Hz)")
    opamp_parser.add_argument("--slew-rate", type=float, default=1e6, help="Slew rate (V/s)")
    opamp_parser. add_argument(
        "--input-impedance", type=float, default=1e6, help="Input impedance (Ω)"
    )
    opamp_parser.add_argument(
        "--output-impedance", type=float, default=75, help="Output impedance (Ω)"
    )
    opamp_parser.add_argument("--output", "-o", help="Output file (default: stdout)")

    # Comparator command
    comp_parser = subparsers. add_parser("comparator", help="Generate comparator model")
    comp_parser.add_argument("--name", required=True, help="Model name")
    comp_parser.add_argument(
        "--delay", type=float, default=1e-6, help="Propagation delay (s)"
    )
    comp_parser.add_argument("--output", "-o", help="Output file (default: stdout)")

    args = parser.parse_args(argv)

    if not args.command:
        parser. print_help()
        return 1

    try:
        if args.command == "opamp":
            model = OpAmp(
                name=args.name,
                open_loop_gain=args.gain,
                bandwidth=args.bandwidth,
                slew_rate=args.slew_rate,
                input_impedance=args. input_impedance,
                output_impedance=args.output_impedance,
            )
        elif args.command == "comparator":
            model = Comparator(
                name=args.name,
                propagation_delay=args.delay,
            )
        else:
            print(f"Unknown command: {args. command}", file=sys.stderr)
            return 1

        spice_code = model.to_spice()

        if args.output:
            model.save(args.output)
            print(f"Model saved to {args.output}")
        else:
            print(spice_code)

        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())