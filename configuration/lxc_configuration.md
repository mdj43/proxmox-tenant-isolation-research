# LXC configuration
- LXC 200 (`lxc-a`) was the victim; LXC 201 (`lxc-b`) was the attacker.
- Both had 2 cores, 2 GB RAM, and 512 MB swap.
- Debian 13 container template; veth interfaces attached to `vmbr0`.
- LXC 200 was unprivileged; UID map `0 100000 65536`.
- No DHCP server was available; temporary runtime addresses were assigned and removed.
- Containers shared host kernel `7.0.2-6-pve`.
- No per-container firewalls were configured.