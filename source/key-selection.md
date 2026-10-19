# Key Selection

When multiple keys are available, SARU presents a Key Selection dialog allowing the user to pick which key to use.

## Selection dialog
![Key selection](./images/key_selection.png)

- The dialog lists candidate keys with details such as comment, fingerprint, type.
- Use the arrow keys or mouse to select a key and click "Select" or press Enter to proceed.
- When autodecline is enabled, the dialog will automatically close after a timeout if no selection is made. 
- If the dialog is closed without a selection, then agent will send empty response to the client (without keys).
- For Windows requests sent through a configured intermediary such as `ssh.exe` or `plink.exe`, SARU identifies the application that started that intermediary. The dialog shows the originating application together with the executable it is using.

## Automatic selection rules

- SARU attempts to automatically narrow candidates using destination constraints (allowed hosts/principals/app identifiers). Keys that do not match the request are excluded from the candidate list.
- If only one candidate remains after applying constraints and policy, SARU will use that key without showing the selection dialog.

## Tips

- Keys are filtered using destination constraints only when requested via agent forwarding.
- Use per-key destination constraints to reduce the need for manual selection.
- Consider giving keys descriptive comments to make selection easier when multiple keys are similar.
