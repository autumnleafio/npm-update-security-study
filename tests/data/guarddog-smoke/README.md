# GuardDog development pair

These six files provide a small, self-contained source pair for the optional
GuardDog implementation smoke check. The base retains a redacted field; the head
uses a fixed dummy authorization string in an existing console-output function.
This is not a reported incident, a main-study case or evidence of real credential
disclosure. Do not execute the package modules or publish the packages.

The files were relocated byte-for-byte from the retired fixture checkout's
session-report 1.1.0 and 1.2.0 directories. Original package metadata is retained
for source-inventory equivalence; the package namespace does not require an
external checkout, dependency installation or registry. Both manifests have no
dependencies or lifecycle scripts, and index.js refers only to local session.js.

Use the root README's run_guarddog_pair.py command to scan these directories as
static text. That command is a separate development scan, never main evidence.
The relocation hashes are recorded in the repository-consolidation checkpoint.
The README itself is outside both scan roots.
