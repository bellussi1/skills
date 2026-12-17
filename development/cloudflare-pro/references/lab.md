# Lab · Preview and production share a resource

Review this synthetic excerpt. It intentionally omits unrelated project settings. Do not deploy it.

```toml
[env.preview]
name = "catalog-preview"
[[env.preview.kv_namespaces]]
binding = "CATALOG"
id = "shared-placeholder"

[env.production]
name = "catalog"
[[env.production.kv_namespaces]]
binding = "CATALOG"
id = "shared-placeholder"
```

## Expected diagnosis

The Worker names differ but the target identifier is the same. Confirm whether the shared resource is intentional. If preview must be isolated, use an approved separate preview namespace and verify that no service fallback still points to production. Leave production untouched.

## Acceptance checks

| Request | Fixture | Expected result |
| --- | --- | --- |
| Preview public lookup | Same key with different values in each store | Preview sentinel only |
| Production configuration review | Previously recorded target | Existing target unchanged |
| Preview without binding | No local resource configured | Clear configuration failure |
| Personalized lookup | Two synthetic accounts using the same path | Each receives its own response |

Run the preview checks with local stand-ins. Do not seed production. If local behavior passes, label actual edge routing unverified until an authorized preview check confirms it.
