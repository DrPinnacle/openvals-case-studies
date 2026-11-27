# Sales, presales and implementation playbook
## Pitch
You cannot govern AI you cannot see. Discover candidate AI usage, reconcile it with approvals, and explain every finding before deciding whether to remediate.
## Buyer map
CISO: unmanaged exposure; CIO/CAIO: AI inventory; governance: ownership and approval evidence; procurement: approved tools; SOC: review queue. Do not promise employee surveillance or confirmed data leakage.
## Discovery questions
Which AI services are approved? Which proxy, DNS, endpoint and SaaS logs are available? Who owns approvals? What retention and privacy rules apply? What is the acceptable false-positive burden?
## Pilot (proposed 4 weeks)
Week 1: obtain written authorization, minimize telemetry, define inventory and labels. Week 2: map authorized DNS/proxy/EDR/CASB exports to normalized event fields, validate coverage and timestamps. Week 3: independent reviewers label stratified samples, run detector on held-out events, adjudicate disagreements. Week 4: report precision, recall (only where ground truth exists), review rate, source coverage and remediation ownership. Agree thresholds with customer before testing; do not extrapolate fixture results.
## Architecture
Authorized telemetry -> normalization -> indicator registry -> approval registry -> explainable rule engine -> review queue -> inventory and governance evidence. Production requirements: RBAC, encryption, retention, pseudonymization, tenant isolation, source health, versioned rules, audit logs and appeals. None are implemented in the prototype.
## Commercial motion
Open-source candidate: schema, rules and local reproduction. Commercial proposal: AIxLence diagnostic, connectors, managed discovery, policy workflows and continuous assurance. These are packaging proposals, not available-feature claims. Pilot CTA: agree a scoped telemetry sample and success criteria.
## Demo narrative
Show approved AI, unauthorized AI, unknown approval and proxy blind spot. Explain why a flag is evidence for review, not proof of exfiltration. Then show measured fixture results and limitations.
