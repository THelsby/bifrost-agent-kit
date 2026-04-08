# bifrost-agent-kit

`bifrost-agent-kit` is a source-level integration kit for agent-backed product
services.

It is intentionally not a shared runtime service.

Each product builds and deploys its own runtime service:

- `odin` embeds the kit for incident, evidence, and remediation work
- `vili` embeds the kit for project, task, and repository work

The kit only defines reusable contracts and lifecycle primitives:

- runtime job envelopes
- execution session records
- capability registration
- lease and heartbeat semantics
- executor and session-store interfaces

Product business logic does not belong here.

Examples of code that should stay product-owned:

- incident prioritisation
- remediation approval policy
- repo branch strategy
- task workflow transitions
- prompt and policy selection per product
