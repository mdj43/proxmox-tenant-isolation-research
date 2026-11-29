#!/usr/bin/env python3
"""Reconstructed SHA-256 benchmark; not the original saved experiment script."""
import argparse, hashlib, time

def victim(iterations=5_000_000):
    digest = b"tenant-isolation-cpu-benchmark"
    start = time.perf_counter()
    for _ in range(iterations):
        digest = hashlib.sha256(digest).digest()
    print(f"iterations={iterations} elapsed_seconds={time.perf_counter()-start:.6f}")
    print(f"digest={digest.hex()}")

def attacker(seconds):
    digest = b"tenant-isolation-contention"
    end = time.monotonic() + seconds
    rounds = 0
    while time.monotonic() < end:
        digest = hashlib.sha256(digest).digest()
        rounds += 1
    print(f"duration_seconds={seconds} hash_rounds={rounds} digest={digest.hex()}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--victim", action="store_true")
    g.add_argument("--attacker-seconds", type=int)
    p.add_argument("--iterations", type=int, default=5_000_000)
    a = p.parse_args()
    victim(a.iterations) if a.victim else attacker(a.attacker_seconds)