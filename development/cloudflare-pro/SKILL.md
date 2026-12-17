---
name: cloudflare-pro
description: "Review Cloudflare Workers, Wrangler environments, routing, DNS, origin connectivity and shared caching with isolated checks."
metadata:
  tags: "development cloudflare devops dns edge-computing"
---

# Cloudflare engineering

Start with one request, its intended environment and the observed outcome. Separate DNS resolution, edge routing, Worker behavior, cache lookup and origin behavior. Confirm the installed Wrangler version and project configuration before recommending commands.

## Establish the deployment boundary

Read the effective configuration for the selected environment, including routes, compatibility settings, storage bindings and service targets. Compare binding names and target identities without printing secrets. Verify environment-specific bindings against the [Wrangler environment guide](https://developers.cloudflare.com/workers/configuration/environments/). A matching binding name alone does not prove isolation.

For a routing problem, inspect the hostname and path before changing DNS. For an origin connection problem, check certificate scope and trust before changing transport settings. For an application failure, correlate a sanitized request identifier with a single deployment version.

## Trace cache behavior

1. Classify the response as public, user-specific or uncertain. Follow the request through rules, Worker code, explicit cache reads and writes, and the origin.
2. For private data, prevent shared reads and writes. Check earlier cached variants separately. Response headers alone may not describe custom Worker behavior.
3. For public data, list every dimension affecting content, including locale and query arguments. Test a warm hit, a changed variant and a cold request.
4. Use local or isolated fixtures first. Keep cache purges, DNS edits and deployments outside a read-only review.

## Report the decision

Return the affected layer, reproducible observation, proposed config or code diff, validation environment and rollback target. Explain which edge behavior still requires an authorized deployed test. Keep Workers code rollback separate from storage changes.

## Practice case

> A Worker serves personalized results through a shared cache.

For a worked example and a failure to check, see [the review notes](references/example.md).

Run the [guided exercise](references/lab.md) to test the workflow against a second scenario.

Record the decision in the [review worksheet](assets/worksheet.md).
