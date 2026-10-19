# Key Usage & Confirmation

## How SARU handles signing requests

When an SSH client requests a signing operation, SARU evaluates the request in three steps:

1. **Match keys:** the agent enumerates loaded keys and determines which key(s) match the request.
2. **Destination constraints:** if a candidate key has destination constraints configured (allowed hosts/principals), SARU evaluates the request data against those constraints and excludes keys that do not match.
3. **Confirmation rules:** if a key is configured to require confirmation and no remembered decision exists for the request, SARU shows a confirmation dialog to the user.

## Confirmation dialog
![Confirmation dialog](./images/confirm_ssh.png)

The confirmation dialog shows information about the request including the key comment, fingerprint, requesting application (when available), and optional extra lines. When a Windows request reaches SARU through a configured intermediary such as `ssh.exe` or `plink.exe`, it shows both the application that launched the intermediary and the connecting executable. The user can choose to:

- **Allow:** perform the signing operation.
- **Deny:** refuse the signing operation.
- **Remember decision:** optionally remember the Allow/Deny decision for a selected duration ("Don't ask again for") so future requests on this key are auto-approved or auto-denied for that time window.

## Remember durations and auto-decline

- The dialog's "Don't ask again for" control lets users select a timeout after which SARU will automatically re-prompt.
- There may be a global auto-decline timeout setting that declines unanswered prompts after a fixed period; consult Settings for notification and auto-decline options.

## Compatibility notes (PuTTY, Windows OpenSSH)

- **PuTTY/Pageant:** SARU provides Pageant compatibility so PuTTY-family clients can request keys through the expected Pageant interface; confirmation dialogs are shown by SARU when requests arrive. PuTTY **don't support destination constraints**, keys with destination constraints will be ignored by PuTTY even if they match otherwise.
- **Windows OpenSSH:** SARU exposes a named-pipe interface compatible with Windows OpenSSH agent expectations; clients using the Windows OpenSSH agent mechanism will be routed to SARU when enabled.
- **Originating-process detection:** the intermediary list is configurable in [Notification settings](settings.md#notification-settings). It affects the application name shown in confirmation and key-selection dialogs, not access to the agent.

## Security model

- Private key material remains in the agent process and is never written to external processes.
- SARU enforces UI-level constraints and destination constraints at runtime before performing cryptographic operations.
