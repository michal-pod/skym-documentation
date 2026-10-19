# Integration Guides

## Pageant compatibility (PuTTY family)

- SARU offers Pageant compatibility so PuTTY and related clients can use SARU as their SSH agent.
- Enable Pageant compatibility in Settings. When enabled, SARU listens for the Pageant IPC mechanism and responds to key enumeration and signing requests.
- Destination constraints is not supported by PuTTY; keys with destination constraints will be ignored by PuTTY even if they match otherwise.
- Note: behaviour of confirmation dialogs is controlled by SARU even when clients expect Pageant semantics.

## Windows OpenSSH named-pipe support

- To use SARU with Windows' OpenSSH clients, enable the named-pipe compatibility in Settings.
- SARU exposes a named-pipe endpoint compatible with the standard Windows OpenSSH agent expectations. Clients that use the OpenSSH agent mechanism should discover and use SARU's named pipe when this mode is enabled.

### Identifying the originating application

OpenSSH clients and PuTTY's `plink.exe` often act as intermediaries for a terminal, IDE, or another SSH-capable application. With **Show originating process** enabled, SARU follows the parent-process chain past configured intermediaries and presents the first non-intermediary application in confirmation and key-selection dialogs. The direct executable is retained in the dialog as the application it is using.

Use **Settings → Notifications → Edit...** to adjust the intermediary list. This changes request attribution only; it does not grant or deny agent access to any executable.



## WSL2 integration

- SARU supports integration with Windows Subsystem for Linux 2 (WSL2) to facilitate SSH key usage within Linux environments on Windows.
- Access to the Windows agent is handled via `saru-npp` helper (named pipe proxy) and `socat` or `saru-ga`.
- To enable WSL2 integration using `socat`, add the following snippet to your WSL2 shell profile (e.g., `~/.bashrc` or `~/.zshrc`):
```bash
if grep -qEi "(Microsoft|WSL)" /proc/version &> /dev/null ; then
    export SSH_AUTH_SOCK=$HOME/.ssh/agent.sock
    ss -a | grep -q $SSH_AUTH_SOCK
    if [ $? -ne 0 ]; then
        rm -f $SSH_AUTH_SOCK
        (setsid nohup socat UNIX-LISTEN:$SSH_AUTH_SOCK,fork EXEC:/path/to/saru-npp.exe >/dev/null 2>&1 &)
    fi
fi
```

## Hyper-V integration

- SARU can integrate with Hyper-V to simplify key access from guest virtual machines.
- Enable Hyper-V integration in Settings and add VMs using the Hyper-V pane. Use "Rescan" to discover running VMs.
- You can use similar techniques (socat or `saru-ga`) to forward the agent socket into Hyper-V guests. To use `socat`, replace socat invocation with:
```bash
socat UNIX-LISTEN:$SSH_AUTH_SOCK,fork VSOCK-CONNECT:2:11888
```
- Note: Hyper-V integration may require administrative privileges or additional permissions depending on the host configuration.
- Note: Confimrmation dialogs and key selection prompts will appear on the host system, not within the guest VM.

## KeePass2 integration
- SARU can integrate with KeePass2 using the KeeAgent plugin to provide SSH key management within KeePass2.
- Install the KeeAgent plugin for KeePass2 from its official repository.
- After installing KeeAgent plugin configure Agent Mode in settings to "Client"

## KeePassXC integration
- SARU can integrate with KeePassXC to facilitate SSH key management within KeePassXC.
- In KeePassXC, navigate to Tools > Settings > SSH Agent and enable "Enable SSH Agent integration", it's recommended to set "Use OpenSSH" in settings as well.

## General notes

- Compatibility layers are provided to maximize interoperability across Windows SSH clients; however, specific client implementations may vary. Test your client(s) after enabling a compatibility mode.
