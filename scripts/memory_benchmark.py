#!/usr/bin/env python3
"""64 MB stride-write benchmark used in the final VM memory test."""
import argparse, time
p = argparse.ArgumentParser()
p.add_argument("--size-mb", type=int, default=64)
p.add_argument("--stride", type=int, default=64)
a = p.parse_args()
data = bytearray(a.size_mb * 1024 * 1024)
start = time.perf_counter()
for i in range(0, len(data), a.stride):
    data[i] = 1
print(f"size_mb={a.size_mb} stride_bytes={a.stride} elapsed_seconds={time.perf_counter()-start:.6f}")