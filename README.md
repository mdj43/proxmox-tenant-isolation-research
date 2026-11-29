# Proxmox Tenant Isolation and Resource-Contention Study

Supplementary artifact for an exploratory comparison of traditional KVM/QEMU VMs and LXC containers on Proxmox VE.

## Research question
How do traditional VMs and LXC containers differ in observed tenant isolation boundaries and susceptibility to cross-tenant resource contention when two tenants share a Proxmox host?

## Contents
- `scripts/`: reconstructed CPU, memory, disk, and TCP test scripts.
- `results/`: recorded measurements and isolation observations.
- `configuration/`: recorded host, VM, and LXC configuration details.
- `docs/`: methodology, limitations, and provenance.

## Recorded results at a glance

| Experiment | LXC | Traditional VM |
|---|---:|---:|
| CPU victim runtime change under contention | +30.9% | +6.94% |
| Disk direct-read throughput change | -62.8% | -10.3% |
| Disk flushed-write throughput change | -30.7% | No degradation observed (+3.4%, not meaningful) |
| Memory victim benchmark change | Not measured comparably | +2.13% |

Both LXC tenants and both VM tenants successfully communicated over their shared `vmbr0` bridge using ICMP and TCP. This is evidence of reachability under the tested configuration, not a demonstrated escape or segmentation bypass.

## Environment summary
- Proxmox VE 9.2-1; host kernel `7.0.2-6-pve`.
- 2019 Intel 16-inch MacBook Pro; 12 logical CPUs / 6 physical cores; approximately 16 GB RAM.
- External USB-C SSD, U32 Shadow, 1 TB.
- LXC 200/201 and VM 100/101 were the victim/attacker pairs.
- Both VM and LXC guests were configured with 2 CPUs and 2 GB RAM; LXC swap was 512 MB.
- Both pairs were attached to `vmbr0`.

## Reproduction
Review scripts before use. They consume CPU/memory or write files under `/tmp`. Re-run in a disposable lab, record host load and exact configuration, and perform multiple trials. See `docs/methodology.md`.

## Interpretation
This was a limited exploratory study on one host. It did not demonstrate tenant escape, host privilege escalation, or unauthorized cross-tenant data access. VM disk throughput values were unusually high for the physical SSD and must be treated as guest-reported measurements affected by the virtualization/storage stack.