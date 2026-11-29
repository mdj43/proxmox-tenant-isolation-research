#!/usr/bin/env bash
# 256 MB dd workload. Run inside a disposable victim guest.
set -euo pipefail
f="${1:-/tmp/tenant-disk-test}"
dd if=/dev/zero of="$f" bs=1M count=256 conv=fdatasync status=progress
dd if="$f" of=/dev/null bs=1M iflag=direct status=progress
rm -f "$f"