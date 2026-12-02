# Free demo hosting

Status: prepared, not deployed.

`render.yaml` uses one Render Free Docker web service in Singapore. It serves the
existing app and saved Muse replies. No live key, paid disk or database is set.
The demo reviewer can approve only the saved demo actions allowed by the core.

## Deploy

1. Publish `render.yaml` to the Finguard GitHub repo.
2. Sign in to https://dashboard.render.com and create a Blueprint from that repo
   and the branch with this file. Keep the compute plan set to Free.
3. Wait for the Docker build and health check to pass. Open the assigned
   `onrender.com` URL and check the saved Anthropic, Nebius and ASML memos.
4. In Render, open Settings > Custom Domains. Use its assigned hostname as the
   target of a Cloudflare CNAME named `finguard`. Start with DNS only. Do not use
   an assumed hostname or change the root domain or other records.
5. Verify the domain in Render and wait for its TLS certificate. Open
   https://finguard.swayamshah.com and repeat the saved memo and demo release flow.

## Limits

- The Mac can be off. Render runs the app.
- The service sleeps after 15 minutes without traffic. Waking takes about a minute.
- Runs, approvals, added files and rules reset on sleep, restart or deploy.
- The shared workspace allowance is 750 free instance hours each month.
- Keep the account without a payment method for a strict free demo. Render can
  suspend the service when its free bandwidth or build allowance runs out.
- This is a demo, not durable production hosting. Saved examples need no model key.
- Do not add a live Muse key unless its separate API cost is wanted.

## Checks

Four saved memo checks passed locally across Anthropic (original and corrected),
Nebius and ASML. Peak process memory was 179 MiB on macOS, with zero live calls.
This is a fit check, not a Linux container or Render performance measurement.
The unchanged app previously passed 1,313 tests, with zero failures, and its eval
gate. A deployed Docker build, cold start, domain and TLS remain to be verified.

Sources: https://render.com/docs/free and https://render.com/docs/compute-plans
