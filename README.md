# Meeting Copilot Studio

AI meeting capture and follow-up platform.

This scaffold records or ingests live conversations, turns them into
searchable transcripts, and produces summaries, action items, and topic
timelines.

## Language Mix

- TypeScript for the web client
- Python for orchestration, prompt management, and storage APIs
- Rust for audio chunking, stream normalization, and low-latency workers

## Product Shape

This is the closest in scale to the translator app:

- one browser UI
- one API service
- one specialized background worker
- shared contracts and schemas
- tests, Docker files, and deployment notes

## Architecture

The web client handles session management, uploads, live capture controls, and
review screens. The Python API coordinates jobs, stores transcripts, manages
search, and prepares AI requests. The Rust worker handles audio ingestion so
the system can process chunks quickly without blocking the API.

Typical flow:

1. A meeting starts from the browser or from a file upload.
2. The Python API creates a job and stores metadata.
3. The Rust worker converts audio into normalized chunks.
4. Python assembles transcript segments and generates summaries.
5. The TypeScript UI renders the final review experience.

## Codebase Layout

```text
meeting-copilot-studio/
  apps/
    web/                  # TypeScript browser UI
  services/
    api/                  # Python HTTP API layer
    audio-worker/         # Rust worker for chunking and stream handling
  shared/
    contracts/            # OpenAPI and JSON schemas
  infra/
    docker/               # Compose files and service images
  tests/
    unit/
    integration/
    e2e/
  docs/
```

## Starter Files

- `apps/web/` contains a TypeScript dashboard that renders meeting summaries.
- `services/api/` contains a Python service that serves overview data and
  health checks.
- `services/audio-worker/` contains a Rust worker that normalizes transcript
  chunks.
- `shared/contracts/` contains the source-of-truth payload schema.
- `Makefile` provides simple build and test entry points for the scaffold.

## Silver Compliance Notes

- No user audio or transcript content is stored without explicit retention
  rules.
- Secrets, API keys, and provider tokens stay in environment variables.
- The API exposes health and readiness checks.
- Contract changes are versioned before UI or worker updates ship.
- The UI stays keyboard accessible for transcript review and editing.
