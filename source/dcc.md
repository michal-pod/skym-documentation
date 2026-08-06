# Destination constraints generator
SARU includes a utility to help generate destination constraints for SSH keys. Destination constraints restrict which hosts, principals a key can be used with.

In the future this tool this tool may be extended to generate destrination constraints files from YAML/JSON input or other formats. For now this is simple to that can by used this way:

```powershell
saru-dcc <known_hosts> <outfile> <constraints...>
```
Where:
- `<known_hosts>` is a path to a known_hosts file containing host keys, is's recommened to create this file using `ssh-keyscan` to gather host keys from target servers. Current version od Windows SSH (9.5p2) keyscan have bug that prevent it from scanning keys.
- `<outfile>` is the path to write the destination constraints file.
- `<constraints...>` is a list of constraints to include, each constraint is in the same format as in `ssh-add`, for example:
  - `host_a` - allow key to be used with host_a
  - `test@host_b` - allow key to be used with principal test on host_b
  - `host_a>host_b` - allow key to be used when connecting to host_b via host_a
  - `host_a>test@host_b` - allow key to be used when connecting to host_b as principal test via host_a