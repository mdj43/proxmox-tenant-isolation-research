# VM configuration
- VM 100 (`debian-vm-a`) was the victim; VM 101 (`debian-vm-b`) was the attacker.
- Both had 2 vCPUs and 2 GB RAM.
- Debian guests; virtual NICs attached to `vmbr0`; guest interface `ens18`.
- `scsi0` on `local-lvm`, `virtio-scsi-pci`.
- Initial disk cache setting was `cache=on`; later VM disk contention comparison used `cache=none` on both VMs.
- QEMU Guest Agent was used for guest command execution.
- No explicit PCI, USB, serial, or audio passthrough entries were found in inspected configs.