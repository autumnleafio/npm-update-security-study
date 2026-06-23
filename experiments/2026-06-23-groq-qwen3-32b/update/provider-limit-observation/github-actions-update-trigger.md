# AI Advisory Evidence Diff Review

- Provider: `groq`
- Model: `qwen/qwen3-32b`
- Evidence diff: `/workspace/results/ai-20260623T012122Z/cases/realistic/github-actions-update-trigger/diff/evidence-diff.json`

AI output is advisory only and must not be used as the sole basis for CI failure.

## Relative Assessment

AI relative assessment unavailable for provider `groq` using model `qwen/qwen3-32b`. Request failed with OpenAICompatibleHTTPError: Groq request failed with HTTP 413 Payload Too Large. Response body: {"error":{"message":"Request too large for model `qwen/qwen3-32b` in organization `org_01ktwph5g9e20aypt3wk37zd4j` service tier `on_demand` on tokens per minute (TPM): Limit 6000, Requested 7064, please reduce your message size and try again. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing","type":"tokens","code":"rate_limit_exceeded"}}
