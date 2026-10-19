# Settings

## Overview

Settings control global SARU behavior: integration modes, notification preferences, auto-start, and Hyper-V integration options. Settings are available from the tray menu.

## Integration settings
![Integration settings](./images/settings_integrations.png)

- **Launch at Windows startup:** enable to start SARU automatically when the user logs in.
- **Pageant compatibility:** enable to provide a Pageant-compatible interface for PuTTY and related clients.
- **Windows OpenSSH named-pipe support:** enable to expose a named-pipe agent endpoint compatible with Windows OpenSSH clients.
- **Hyper-V integration:** choose to enable integration with Hyper-V to discover VMs and provide key access for guests.
- **Enable debug console:** enables debug console window for logging agent activity, debug console is accessible from the tray menu and when you click middle mouse button on tray icon.
- **Debug level:** choose the verbosity of debug logging.

## Notification settings
![Notification settings](./images/settings_notifications.png)

- **Show notifications on key usage:** display a notification popup when a key is used for authentication.
- **Notify on key operations:** notify when keys are loaded or removed.
- **Notify when key operation is declined:** notify when a request is denied.
- **Require confirmation for every use:** force confirmations globally (overrides per-key remembered decisions).
- **Show key selection when multiple keys are available:** force the selection dialog whenever more than one key could be used.
- **Auto-decline request after 30 seconds:** automatically decline unanswered confirmation prompts and key list selection after a timeout.
- **Force notifications on top:** ensure that key selection and confirmation dialogs are shown on top of other windows.
- **Show originating process:** when a request reaches SARU through a configured intermediary such as `ssh.exe` or `plink.exe`, show the application that launched that intermediary. Confirmation and key-selection dialogs display both the originating application and the connecting executable.
- **Edit...:** open the list of executables that SARU skips while walking the parent-process chain. Add or remove entries when another SSH wrapper should be treated as an intermediary. The initial list contains the standard Windows OpenSSH client and detected PuTTY `plink.exe` installations.

![Skipped executables](./images/skipped_applications.png)

The list affects only how SARU identifies and displays the requesting application; it does not block an executable from using the agent.


## Hyper-V settings
![Hyper-V settings](./images/settings_hyperv.png)

- The Hyper-V pane lists discovered virtual machines and lets you add or remove VM entries.
- This page is visible only when Hyper-V is installed.
- VM access can be disable/enabled using double click on a VM entry or pressing space when selected.
- Use "Rescan" to refresh the VM list, and "Delete" to remove a VM entry.
- Rescanning the Hyper-V menu requires elevated permissions; SARU will prompt for consent if needed.
- If elevated permissions are unavailable, user can add VM entries manually using the VM GUID and name.
