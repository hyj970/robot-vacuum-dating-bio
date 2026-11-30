#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line, the funniest dating-app bio a robot vacuum cleaner
would write about itself, to /output/entry.txt.
"""
import os

BIO = "I clean up after myself, always come home to my dock, and I only eat socks when I'm nervous. (I'm always nervous.)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
