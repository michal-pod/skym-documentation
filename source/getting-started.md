# Getting Started

## First run

- Launch SARU from the Start Menu or run the built executable from the `build/` output folder.
- SARU will install a system tray icon; right-click the icon to access the main menu.

## Loading and managing keys

- Add keys via external tools such as `ssh-add`, [KeePass2](https://keepass.info/) with [KeeAgent](https://lechnology.com/software/keeagent/) plugin or [KeePassXC](https://keepassxc.org/).
- When a private key is loaded, SARU stores it in memory inside the agent process.
- Use the "Copy" button on key list to copy a public key identifier for sharing or pasting into remote servers' `authorized_keys`.

## Key list overview

- The main key list shows loaded keys and metadata such as comment, type, and any constraints (for example: expiry or requirement for confirmation).
- The key list dialog includes controls to manage key constraints.

## Basic workflow example

1. Load an existing private key into SARU.
2. Initiate an SSH connection from a client (PuTTY, Windows OpenSSH, etc.).
3. SARU evaluates the client request against the loaded keys, destination constraints, and confirmation rules.
4. If a confirmation is required, SARU shows a confirmation dialog to Allow or Deny the signing request.
5. If allowed (or remembered), SARU performs the signing operation and the SSH client proceeds to authenticate.

