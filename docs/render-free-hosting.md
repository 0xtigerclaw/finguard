# Free demo hosting

The public demo is [FinGuard at Artha Labs](https://finguard.arthalabs.org/#/check).

`render.yaml` uses one Render Free Docker web service in Singapore. It serves the
existing app and saved Muse replies. No live key, paid disk or database is set.
The demo reviewer can approve only the saved demo actions allowed by the core.

## Deploy

1. Keep the service on the free plan and deploy the tested commit on
   `codex/free-render-hosting` through Render's Manual Deploy menu.
2. Keep the old finguard.swayamshah.com custom domain and its CNAME on Render
   so the server can send a permanent 308 to the same path on finguard.arthalabs.org.
3. The Cloudflare Worker `artha-finguard` serves finguard.arthalabs.org via
   the assigned Render origin at finguard-3bxw.onrender.com. Use that origin
   for upstream requests to avoid redirect loops.
4. Check that the old link leads to [the sample memo](https://finguard.arthalabs.org/#/check).
   Replay a saved example and verify that its source page opens.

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
gate. Recheck the deployed build, cold start, domain and TLS after each move.

Sources: https://render.com/docs/free and https://render.com/docs/compute-plans
