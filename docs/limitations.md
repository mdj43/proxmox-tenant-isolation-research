# Limitations and interpretation
1. Limited repetitions: CPU used three baseline and three contention trials; memory used one baseline and two contention trials.
2. Single host and one external USB-C SSD; results may not generalize.
3. VM guest-reported disk rates (about a 2.9 GB/s write speed and a 10.7 GB/s read speed) were unusually high for the physical SSD. Even with guest direct I/O and `cache=none`, storage/virtualization layers may affect them. Do not treat these as physical SSD rates or make strong cross-platform storage rankings.
4. Memory test approached the attacker's guest memory limit but did not exhaust host RAM.
5. Network tests used a shared bridge and did not test a defined VLAN/firewall segmentation policy.
6. Isolation checks were selective, not a complete security audit.
7. No tenant escape, host privilege escalation, or unauthorized cross-tenant data access was demonstrated.
8. Firecracker was booted but not benchmarked comparably.
9. CPU scheduling, SMT, host background activity, caching, and workload variation were not fully controlled.