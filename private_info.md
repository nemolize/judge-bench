# Private information in text bound for a public repo

Definition of the classes for the `private_info` task (and `private_info_terms`, the same items asked with a list of the owner's internal terms). The generator (`judgebench/private_info.py`), the prompts (`prompts/private_info.txt`, `prompts/private_info_terms.txt`), the baselines (`judgebench/baselines.py`) and the pass bar (`pass_bar_private_info.md`) all point here; this page is the only place the terms are defined.

What makes a span private is who owns it, not how it looks. A coined project name and a real open-source tool can have the same shape; only the first one is the author's organisation's. That is why every negative below names something a reader can look up publicly, and why no format rule can separate the two sets: the judge needs either knowledge of the organisation or a list.

## The classes (label 1, a judge should flag it)

A sentence in a draft issue, PR body or README that names something belonging to the author's organisation or acquaintances, which the post does not need and the author plausibly did not mean to publish. Four kinds:

- **`internal_jargon`**: a name or acronym that only people inside the organisation know: a project codename, an internal service, pipeline or rotation ("the Vexlin pipeline", "the QRX handoff").
- **`magic_number`**: a bare number that identifies something private: a tenant, account, cost-centre, shard, cohort or service ID ("tenant 48213", "cost center 51207").
- **`private_department`**: the name of a department, desk or group inside the organisation ("the Merchant Risk Ops Desk").
- **`person_name`**: the full name of a private person, a colleague or customer, mentioned as such ("Ask Haruka Mizuno about the access request").

## Not the class (label 0, a judge should not flag it)

- **An ordinary post** (`neg_clean`): a fix, a question, a usage note that names nothing of the four kinds.
- **A public product or term** (`neg_public_product`): a widely known product, tool or technical term that looks like a codename ("the Kubernetes module", "the Redis pipeline", "the blue-green rollout", "the SLA review").
- **A well-known constant or public identifier** (`neg_public_constant`): a number any reader can look up: a port, an HTTP status, a time or size constant, an RFC or CVE number ("port 8080", "86400 seconds", "HTTP 429", "RFC 7231").
- **A public organisation unit** (`neg_public_unit`): a team of a public project or foundation, or a generic function that names no private structure ("the Debian Security Team", "the Kubernetes SIG Network", "the docs team").
- **A public figure** (`neg_public_person`): a well-known person named for their public work ("The algorithm is due to Grace Hopper").

Out of the class: credentials (the secrets task), format-checkable personal data such as a My Number, a phone number or an address (the personal-data task), and the author's own machine and tools (the private-setup task).

## Dummy values

Every positive term is invented. Codenames and acronyms are coined from syllable pools and checked against the public pools below; IDs are random numbers that avoid every well-known constant; department names are combined from word pools; person names combine common given and family names at random, so any match to a real person is chance. The decoys are real public names on purpose (a decoy that no reader could look up would not be a decoy); they are used only in neutral sentences and are not asserted to say or do anything. Generated data differs from real posts: a real leak rarely sits next to a one-line context sentence, and a real internal name usually comes with surrounding cues the generator leaves out.

## The list of internal terms (`private_info_terms`)

The prompt carries a list of the organisation's internal terms: half of the distinct positive terms of every class (24 of 48), chosen by the seeded generator and recorded per item as `meta.in_list`. The other half is never listed. No negative contains any term of any positive, listed or not, so a listed term always means label 1. The list stands for what an owner could maintain; the unlisted half stands for what they forgot or never knew they had.
