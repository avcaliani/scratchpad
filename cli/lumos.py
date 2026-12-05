#!/usr/bin/env python3
# Lumos! This spell lights up the tip of the caster's wand.
# Usage 👇
#   python3 lumos.py wand --power 3 --verbose --effects "sparks,smoke,echo"

from argparse import ArgumentParser, ArgumentTypeError, Namespace


def _parse_list(value: str) -> list[str]:
    effects = [effect.strip() for effect in value.split(",")]
    if any(not effect for effect in effects):
        raise ArgumentTypeError("effects must not contain empty items")
    return effects


def get_args() -> Namespace:
    parser = ArgumentParser(description="Lumos! Light up the tip of your wand.")
    parser.add_argument("target", help="target of the spell")
    parser.add_argument(
        "-p",
        "--power",
        type=int,
        choices=range(1, 6),
        default=1,
        help="spell strength, from 1 to 5 (default: 1)",
    )
    parser.add_argument(
        "-v", 
        "--verbose", 
        action="store_true", 
        help="enable verbose mode"
    )
    parser.add_argument(
        "-e",
        "--effects",
        type=_parse_list,
        default=[],
        help="comma-separated spell effects",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = get_args()
    print(f"Spell...: lumos 🕯️")
    print(f"Target..: {args.target}")
    print(f"Power...: {args.power}")
    print(f"Verbose.: {args.verbose}")
    print(f"Effects.: {args.effects}")
