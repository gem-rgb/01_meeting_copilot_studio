# Shared Contracts

This directory defines the source-of-truth payloads used by the web UI, the
Python API, and the Rust worker.

- `contracts/openapi.json` describes the HTTP surface.
- `contracts/meeting-overview.schema.json` describes the meeting summary
  payload that the API returns and the frontend renders.
