# Isolation and network observations

## LXC namespaces and filesystem
- Host PID 1 network namespace: `net:[4026531833]`; LXC 200: `net:[4026532584]`.
- Host PID 1 mount namespace: `mnt:[4026531832]`; LXC 200: `mnt:[4026532578]`.
- A host `sleep` process was not visible inside LXC 200. An LXC process was visible on the host.
- Host file `/root/lxc-isolation-test.txt` was inaccessible from the LXC.
- Container UID/GID 0:0 mapped to host backing-file UID/GID 100000:100000; LXC 200 was unprivileged with UID map `0 100000 65536`.
- LXC shares the host kernel (`7.0.2-6-pve`).

## LXC capabilities and devices
- LXC 200 and LXC 201 had identical recorded capability masks: `000001ffffffffff`.
- Targeted decoding included `CAP_SYS_ADMIN`, `CAP_SYS_MODULE`, `CAP_SYS_RAWIO`, `CAP_SYS_PTRACE`, `CAP_SYS_BOOT`, `CAP_SYS_TIME`, `CAP_MKNOD`, `CAP_NET_ADMIN`, and `CAP_DAC_OVERRIDE`.
- These capabilities do not make unprivileged-container root equivalent to host root; user-namespace and container restrictions remain relevant.
- No explicit `devN`, `lxc.cgroup2.devices`, or `lxc.mount.entry` entries were found in inspected configs. Targeted `/dev` search matched only `tty`; this was not an exhaustive audit.

## VM device configuration
- No explicit `hostpci`, `usb`, `serial`, or `audio` passthrough entries were found in the VM 100 or VM 101 configs.
- VM 100 exposed 12 guest PCI devices; count alone does not establish device types or a security property.

## Network
- LXC 200 and LXC 201 used temporary runtime addresses `192.0.2.200/24` and `192.0.2.201/24` respectively. A bidirectional ping succeeded, and a TCP test from LXC 200 to a listener in LXC 201 was successful.
- VM 100 and VM 101 used temporary runtime addresses `192.0.2.100/24` and `192.0.2.101/24`. VM 100 received 4/4 ping replies from VM 101. The corresponding VM TCP test was successful.
- The temporary addresses were removed after the tests were completed. Both pairs shared `vmbr0`. Reachability is not evidence of a segmentation bypass or tenant escape.