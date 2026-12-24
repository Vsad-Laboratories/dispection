#!/usr/bin/env python3
"""Reusable argument parser boilerplate for Dispection agents.

Use this module instead of writing argparse from scratch every time.
"""

import argparse


def get_parser(description: str = "Dispection task", *, add_verbose: bool = True) -> argparse.ArgumentParser:
    """Return a configured ArgumentParser instance.

    Args:
        description: Task description for the help text.
        add_verbose: Whether to add the --verbose flag.

    Returns:
        A configured ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(description=description)

    # Common arguments — agent can add more as needed
    parser.add_argument(
        "--input",
        help="Input file path",
        default=None,
    )
    parser.add_argument(
        "--output",
        help="Output file path",
        default=None,
    )
    if add_verbose:
        parser.add_argument(
            "--verbose",
            help="Enable verbose/output",
            action="store_true",
        )

    return parser


def parse_args(description: str = "Dispection task", *, add_verbose: bool = True) -> argparse.Namespace:
    """Parse command-line arguments and return the namespace.

    Convenience wrapper around :func:`get_parser` and ``parse_args()``.

    Args:
        description: Task description for the help text.
        add_verbose: Whether to add the --verbose flag.

    Returns:
        Parsed arguments namespace.
    """
    return get_parser(description, add_verbose=add_verbose).parse_args()