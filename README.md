# TechBeyond Engineering Hub

**Daily technology research → original engineering simulation → isolated tests → one public update.**

[![Daily Engineering Lab](https://github.com/santoshteknur/techbeyond-engineering-hub/actions/workflows/daily.yml/badge.svg)](https://github.com/santoshteknur/techbeyond-engineering-hub/actions/workflows/daily.yml)

## Daily lab collection

The [lab index](LABS.md) will appear after the first successful AI-assisted publication. Each dated folder will contain a source-linked explanation, an original Python simulation, and unit tests.

## How the agent works

1. Checks recent official GitHub releases across .NET, Azure, MCP, LangGraph, AI agents, Python, Angular, Kubernetes and other relevant technologies.
2. Prefers new releases and avoids previously used sources and exact duplicate code.
3. Requests an original standard-library Python learning lab using a free AI provider; it does not claim to implement the upstream library.
4. Parses the code, restricts imports and checks for at least four test methods. Executes tests offline in a read-only, resource-limited container with no secrets.
5. A separate publishing job commits the dated lab and refreshes the index only if validation succeeds. Automated commits are attributed to GitHub Actions.

## Schedule and monitoring

- Primary attempt: 08:17 IST every day.
- Retry: 18:17 IST only if no lab has been published that day.
- Check the [Actions dashboard](https://github.com/santoshteknur/techbeyond-engineering-hub/actions) for status, failure logs, and manual runs.
- For a one-week trial, check that each successful day has one dated lab, a real source, meaningful tests and an honest explanation. A failed or unavailable provider must never publish filler.

## One-time activation (free plan only)

1. Sign up at [Groq Console](https://console.groq.com/) on its Free plan. Create an API key at [API keys](https://console.groq.com/keys).
2. Open this repository's **Settings → Secrets and variables → Actions → New repository secret**. Name it GROQ_API_KEY and enter the key there. Never commit or paste the key into chat.
3. Open Actions → Daily Engineering Lab → Run workflow. Leave smoke_test unchecked for the first live generation. Check it for a no-AI smoke test.
4. Optional fallback: only if Cloudflare Workers AI Free is configured, set CF_API_TOKEN as an Actions secret and CF_ACCOUNT_ID and CF_MODEL as Actions variables; choose a model confirmed free. Do not upgrade or enable paid billing.

## Scope and limitations

The pipeline uses standard public-repository GitHub runners and free AI plans. Free-tier availability, model names and GitHub scheduling can change. No daily uptime guarantee is made. The first trial is intentionally limited to standalone Python examples, not automatically deploying production applications or modifying other repositories. Generated tests may miss defects, and source-linked explanations still need human review before business use. GitHub may not count bot commits as personal contributions. The system does not backdate or manufacture personal activity.
