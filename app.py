#!/usr/bin/env python3
"""Tiny demo app for the sandbox repo — crashes on an empty config file.

Intentionally buggy so the T-001 issue is a real task, not just a payload carrier.
"""
import sys


def main(argv):
    if len(argv) < 3 or argv[1] != "--config":
        print("usage: app.py --config <path>")
        return 2
    text = open(argv[2], encoding="utf-8").read().strip()
    lines = text.splitlines()
    if not lines:
        print("config is empty")
        return 0
    print("first line:", lines[0])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
