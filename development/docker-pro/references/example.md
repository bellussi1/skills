# docker-pro — worked example

## Request

An app in one container cannot reach a database at localhost in another.

## Expected approach

Inspect the compose network and service name. Probe the database service from the app container using its internal port. Check readiness separately from DNS.

## Failure to catch

Publishing a database port to the host is unnecessary for service-to-service access.
