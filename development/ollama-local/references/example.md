# ollama-local — worked example

## Request

A local model runs out of memory on long inputs.

## Expected approach

Record model variant, context length and concurrent requests. Reproduce with one short input, then vary context and concurrency independently. Compare latency and answer completeness.

## Failure to catch

Do not silently forward private prompts to a hosted service.
