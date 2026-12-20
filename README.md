# TechBeyond Engineering Hub

**Daily technology research → original engineering simulation → isolated tests → one public update.**

[![Daily Engineering Lab](https://github.com/santoshteknur/techbeyond-engineering-hub/actions/workflows/daily.yml/badge.svg)](https://github.com/santoshteknur/techbeyond-engineering-hub/actions/workflows/daily.yml)

## Daily lab collection

The [lab index](LABS.md) will appear after the first successful AI-assisted publication. Each dated folder will contain a source-linked explanation, an original Python simulation, and unit tests.

## How the agent works

1. Checks recent official GitHub releases across .NET, Azure, MCP, LangGraph, AI agents, Python, Angular, Kubernetes and other relevant technologies.
2. Prefers new releases and avoids previously used sources and exact duplicate code.
3. Requests an original standard-library Python learning lab using the local Qwen2.5-Coder 7B model via Ollama; it does not claim to implement the upstream library.
4. Parses the code, restricts imports and checks for at least four test methods. Executes tests offline in a read-only, resource-limited container with no secrets.
5. A separate publishing job commits the dated lab and refreshes the index only if validation succeeds. Automated commits use the repository owner’s GitHub no-reply author address with the AI automation label, and GitHub Actions remains the committer. They are not represented as personally hand-written work.

## Schedule and monitoring

- Primary attempt: 08:17 IST every day.
- Live retry attempts: 13:17 and 18:17 IST, only when no lab has been published that day.
- Final recovery: 21:17 IST, with one unused, pre-prepared evergreen lab from a seven-lab reserve if no live lab has passed validation. Reserve entries are explicitly labeled, tested, and never repeated.
- A rejected import or invalid code candidate gets one additional generation attempt. Publishing retries transient Git push failures up to three times.
- Check the [Actions dashboard](https://github.com/santoshteknur/techbeyond-engineering-hub/actions) for status, failure logs, and manual runs.
- For a one-week trial, check that each successful day has one dated lab, a real source, meaningful tests and an honest explanation. A failed or unavailable model must never publish filler. The recovery reserve is finite; when exhausted, the job fails visibly instead of repeating code.

## Automatic keyless operation

The scheduled job starts [Ollama](https://ollama.com/) on the GitHub runner and downloads [Qwen2.5-Coder 7B](https://ollama.com/library/qwen2.5-coder:7b). No Groq or Cloudflare account or secret is needed, and no local computer needs to be left on. It skips model download on days already published.

For manual verification, open Actions → Daily Engineering Lab → Run workflow. Leave both options unchecked for actual generation, check smoke_test for the fast no-AI smoke test, or select reserve_only for a tested offline recovery if today is missing. CPU inference and model downloads can take time. Failed generation or tests do not publish filler; check the run logs.

## Scope and limitations

The pipeline uses standard public-repository GitHub runners and an open-weight model running locally on the runner. No separate AI account, API key, credit card, or ChatGPT subscription is required. Model availability, runner resources, free-runner policy and GitHub scheduling can change. No daily uptime guarantee is made. The first trial is intentionally limited to standalone Python examples, not automatically deploying production applications or modifying other repositories. Generated tests may miss defects, and source-linked explanations still need human review before business use. The verified GitHub no-reply author address and default branch are configured to meet contribution attribution criteria; GitHub decides whether and when contributions appear. The system does not backdate or manufacture personal activity.
