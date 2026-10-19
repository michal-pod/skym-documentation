# Overview

## Purpose

SARU is a Windows SSH agent and key manager that provides a secure, user-friendly way to manage private SSH keys on a Windows desktop. It stores private keys inside the agent process and answers signing requests from SSH clients respecting configured constraints and user confirmation rules.

## Key features

- GUI key list showing loaded keys and their metadata.
- Per-key confirmation prompts with optional "remember for" durations (temporary allow/deny decisions).
- UI-level constraints such as expiry reminders and visibility controls for keys.
- Compatibility with Pageant-style clients and with Windows OpenSSH via a named-pipe interface.
- Hyper-V integration to assist in exposing keys to guest VMs.
- Notifications for key usage, operations, and declined requests.
- Originating-process detection for SSH requests launched through OpenSSH or PuTTY helpers.

## Agent protocol support

SARU implements the standard SSH agent protocol operations required by SSH clients. Supported pieces of the agent protocol include:

- **Key enumeration:** SARU exposes a list of public keys to requesting clients so they can determine which key(s) to use.
- **Signing requests:** SARU performs cryptographic signing operations using keys it manages; private key material never leaves the agent.
- **Compatibility:** SARU provides compatibility layers so that applications expecting Pageant or Windows OpenSSH agent interfaces can communicate with it (Pageant compatibility and named-pipe support for Windows OpenSSH).
- **Destination constraints:** SARU supports per-key destination constraints (for example: allowed host fingerprints, allowed principals). When a signing request arrives the agent evaluates the request metadata against a key's destination constraints and will only proceed with signing if the constraints allow it (and any configured confirmation rules are satisfied).
- **Locking/unlocking:** SARU supports locking the agent with a passphrase. When locked, the agent will not respond to any requests until it is unlocked by the user and all private keys are encrypted in memory.

## What SARU does not do

- Modify private key files on disk or change the underlying cryptographic lifetime of keys. UI-level expiry/constraints are enforced by the agent at runtime (prompts, selection behaviour, or visibility), but they do not alter the key material itself or the file-system metadata of key files.
- Implement its own SSH client or server. It is an agent that works alongside existing SSH clients.
- Generate SSH keys. Users must generate keys using other tools (such as `ssh-keygen` or `puttygen`) before loading them into SARU.
- Support SSH certificates (may be added in future releases).
- Load keys automatically from files; keys must be loaded into the agent via external tools (for example `ssh-add`, KeePass2, KeePassXC) or via the UI where supported.
