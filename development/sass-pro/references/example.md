# sass-pro — worked example

## Request

A theme variable override changes unrelated components.

## Expected approach

Trace module configuration and generated selectors. Scope runtime theme tokens to a container, compile both themes and inspect a sibling outside that container.

## Failure to catch

A global override may pass the themed screenshot while breaking the default.
