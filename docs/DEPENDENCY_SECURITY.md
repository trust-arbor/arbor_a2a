# Dependency security

The optional gRPC server uses grpc_server 1.1.0 with Cowboy 2.22.0 and
Cowlib 2.23.0 in the lockfile. The previous Cowlib advisory exception has
been removed. The default package consumer excludes the optional server.

Keep Cowboy's `invalid_response_headers: error_terminate` setting.
`scripts/check_dependency_policy.py` verifies the Cowboy version and
the vendor default, then runs `mix hex.audit` without advisory exceptions.

Run the policy check and `npm audit --prefix test/interop` after dependency changes.
Canonical protocol snapshots and generated derivatives retain Apache-2.0
attribution under `priv/licenses/`; repository-only peer tooling is not packaged.
