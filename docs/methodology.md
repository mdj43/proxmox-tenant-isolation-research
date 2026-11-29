# Methodology

Two tenants of each virtualization type were paired: VM 100 (victim) / VM 101 (attacker), and LXC 200 (victim) / LXC 201 (attacker).

## CPU contention
The victim ran a five-million-iteration Python SHA-256 workload. Three baseline measurements and three measurements under a single-worker SHA-256 attacker workload were recorded. Runtime change was calculated as `((contention median - baseline median) / baseline median) * 100`.

## Disk contention
The victim measured a 256 MB flushed write (`dd`, `conv=fdatasync`) and direct read (`iflag=direct`). The attacker repeatedly wrote and flushed a 256 MB file. The later VM comparison used `cache=none` on both VM disks. Throughput change was calculated as `((contention - baseline) / baseline) * 100`.

## Memory pressure
The final VM test used a 64 MB bytearray with one byte written every 64 bytes. The VM 100 baseline was 0.094 second; under VM 101 pressure the two measurements were 0.097 second and 0.095 second. VM 101 touched about 1.7 GB and reported about 1.9 GB used with 50 MB available.

## Isolation and networking
Selected namespace identifiers, process visibility, filesystem access, UID mapping, capabilities, and device configuration were inspected. Temporary IPs on the shared `vmbr0` bridge enabled ICMP and TCP tests. These tests measured reachability, not escape.

## Firecracker
Firecracker v1.17.0 was installed and one microVM booted to a login prompt. A comparable benchmark series was not completed.