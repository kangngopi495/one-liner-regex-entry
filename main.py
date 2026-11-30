#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one programmer one-liner (<=140 chars) to /output/entry.txt.
Deterministic: the same text on every run.
"""
import os

JOKE = "Our production regex has matched every email since 2019, and nobody alive on the team will touch it, so we just deploy around it and pray."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
