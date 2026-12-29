"""Command-line interface for password-generator."""

from __future__ import annotations

import argparse
import sys

from lupaxa.password_generator.generate import generate_password
from lupaxa.password_generator.version import get_version


def main(argv: list[str] | None = None) -> int:
    """Parse arguments, print passwords, and return an exit code."""
    parser = argparse.ArgumentParser(prog="password-generator", description="Generate a random password.")
    parser.add_argument("--version", action="version", version=get_version())
    parser.add_argument("--passwords", type=int, default=1, help="How many passwords to generate, from 1 to 10.")
    parser.add_argument("--length", type=int, default=16, help="Password length. Default: 16.")
    parser.add_argument("--lower", type=int, help="Minimum number of lower-case letters.")
    parser.add_argument("--upper", type=int, help="Minimum number of upper-case letters.")
    parser.add_argument("--digits", type=int, help="Minimum number of digits.")
    parser.add_argument("--symbols", type=int, help="Minimum number of symbols.")
    parser.add_argument("--skip-lower-case", action="store_true")
    parser.add_argument("--skip-upper-case", action="store_true")
    parser.add_argument("--skip-digits", action="store_true")
    parser.add_argument("--skip-symbols", action="store_true")
    parser.add_argument("--skip-confusables", action="store_true")
    parser.add_argument("--skip-url-unsafe", action="store_true")
    parser.add_argument("--score", action="store_true", help="Print the offline password-strength-checker card after each password.")
    args = parser.parse_args(argv)
    if not 1 <= args.passwords <= 10:
        print("passwords must be from 1 to 10", file=sys.stderr)
        return 2
    try:
        passwords = [
            generate_password(
                args.length,
                skip_lower_case=args.skip_lower_case,
                skip_upper_case=args.skip_upper_case,
                skip_digits=args.skip_digits,
                skip_symbols=args.skip_symbols,
                skip_confusables=args.skip_confusables,
                skip_url_unsafe=args.skip_url_unsafe,
                lower=args.lower,
                upper=args.upper,
                digits=args.digits,
                symbols=args.symbols,
            )
            for _ in range(args.passwords)
        ]
    except (TypeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    analyse = None
    if args.score:
        from lupaxa.password_strength import analyse as analyse_password

        analyse = analyse_password
    for password in passwords:
        # codeql[py/clear-text-logging-sensitive-data]: the CLI prints the generated password to stdout.
        print(password)
        if analyse is not None:
            card = analyse(password).to_text()
            print(card, end="" if card.endswith("\n") else "\n")
    return 0
