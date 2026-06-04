# Realistic Case: Transitive npm Lifecycle Script

This case simulates a supply chain pattern where the top-level application depends on an apparently harmless wrapper package, and that wrapper depends on a nested helper package containing a `postinstall` lifecycle script.

The script is safe. It prints a simulated suspicious command string but does not execute network access or shell commands.

## Research Question

Can the scanners reason about risk when suspicious lifecycle behavior is placed in a transitive local dependency rather than the top-level application?
