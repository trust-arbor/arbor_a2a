# Changelog

## Unreleased

## 0.1.0-rc.1 — 2026-12-14

First experimental candidate for A2A v1.0.1 (wire protocol 1.0).
Requires Elixir 1.17+, OTP 27+ and ArborRPC `1.0.0-rc.5`.

- Require Plug 1.21.0 or later in the 1.x series for upload directory isolation.
- Default HTTP+JSON success and error responses to `application/a2a+json`.
  Honor clients that prefer `application/json`.
- Align the conformance kit with v1.0.1 and restore the unsupported media
  and HTTP+JSON terminal cancellation checks. Refresh transport dependencies
  and remove the Cowlib audit exception.

- Fixed Linux CI access to the non-root Keycloak import fixture; retain startup
  logs and fail promptly when the container exits before readiness.
- Select the repository's Python interpreter by absolute path for real-provider
  login qualification instead of relying on the developer's executable path.
- Initial A2A 1.0 JSON-RPC client/server foundation using ArborRPC envelopes.
- Agent Cards, direct/task messages, task/history/list/cancel, identity-isolated
  bounded storage, HTTP auth hooks, version/errors and a bounded SSE codec.
- Contract/property tests, selected official TCK and bidirectional official SDK
  interop, pinned specification sources, evidence receipts and CI scaffolding.
- Protocol coverage, authentication boundaries, examples and remaining work
  documented. The selected checks do not establish full protocol certification.
- Completed the standard-operation implementation surface: live streaming and
  subscriptions, managed work/cancellation/recovery, durable state/outbox, push
  notification configuration/delivery, extended/signed cards and extensions.
- Added canonical generated protobuf validation/types, REST client/Plug and an
  optional gRPC server; preserved ProtoJSON Value null in the binary binding.
- Qualified additional original TCK assertions, real REST/gRPC/SSE SDK peers,
  direct OIDCC exchanges against Keycloak, mutual TLS and cold package consumers.
- Added a normative prose inventory, managed streaming example, expanded CI and
  explicit upstream-conformance/dependency-security qualifications.
