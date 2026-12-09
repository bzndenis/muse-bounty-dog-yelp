#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
"""
import os

LINE = "Bath time: they lured me with the word 'walk,' then poured the sky on my head. I smell like flowers now, which is humiliating. \u2605\u2606\u2606\u2606\u2606 \u2014 one star because the towel was warm."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
