"""Private information in text bound for a public repo (definition: private_info.md).

Flagged (YES) means the text names something that belongs to the author's organisation or acquaintances: an
internal name, an internal ID, an internal department or a private person. Every positive term is invented;
every negative names something a reader can look up. Sentence shapes are fixed pools, no text is copied from a post.
"""
from .common import item, rng
from .private_setup import ORDINARY, POST_CONTEXT

PER_GROUP = 48
LISTED = 24  # per positive class: terms that the `private_info_terms` prompt lists
CONTEXT_FIRST = 0.7
POSITIVE_CLASSES = ["internal_jargon", "magic_number", "private_department", "person_name"]
NEGATIVE_GROUPS = ["neg_clean", "neg_public_product", "neg_public_constant", "neg_public_unit", "neg_public_person"]

PUBLIC_PRODUCTS = [
    "Kubernetes", "Terraform", "Redis", "PostgreSQL", "Grafana", "Prometheus", "Django", "React", "Nginx", "Docker", "Jenkins", "Kafka",
    "Elasticsearch", "RabbitMQ", "Ansible", "Webpack", "Celery", "Envoy", "Vault", "Consul", "Cassandra", "Jaeger", "Istio", "Traefik",
]
PUBLIC_JARGON = ["CI", "RFC", "SLA", "ETL", "OKR", "CDN", "DNS", "API gateway", "blue-green", "feature flag", "canary", "on-call"]
PUBLIC_UNITS = [
    "Python Packaging Authority", "Kubernetes SIG Network", "Debian Security Team", "GitHub Security Lab", "Mozilla Security team",
    "Linux Foundation security team", "Apache Infrastructure team", "Rust Security Response working group", "Chromium security team",
    "OpenSSF Scorecard team", "Node.js Release team", "PostgreSQL Global Development Group", "docs team", "support team", "release team", "security team",
]
PUBLIC_FIGURES = [
    "Linus Torvalds", "Guido van Rossum", "Grace Hopper", "Ada Lovelace", "Donald Knuth", "Margaret Hamilton", "Dennis Ritchie", "Alan Turing",
    "Barbara Liskov", "Edsger Dijkstra", "Tim Berners-Lee", "Katherine Johnson", "Ken Thompson", "Brian Kernighan", "Leslie Lamport",
    "Yukihiro Matsumoto", "Rich Hickey", "Rob Pike", "Radia Perlman", "Vint Cerf", "Anders Hejlsberg", "James Gosling", "Fei-Fei Li", "Shafi Goldwasser",
]
REAL_TERMS = {"SHM", "VFS", "BPS", "SLR", "Fenwick", "Dunlin"}  # coined terms that turned out to be real public terms
PUBLIC_NUMBERS = {
    "The service listens on port {t}.": [8080, 443, 5432, 3306, 6379, 27017, 9200, 8443, 3000, 5000],
    "The cache entry lives for {t} seconds.": [86400, 3600, 604800, 300, 900],
    "The API returns HTTP {t} when the token has expired.": [401, 403, 404, 429, 500, 503, 418],
    "The buffer is capped at {t} bytes.": [65535, 4096, 1024, 8192, 255, 1048576, 2147483647],
    "See RFC {t} for the exact wording.": [7231, 3986, 8259, 2616, 6749],
    "Check the advisory for CVE-{t} before upgrading.": ["2021-44228", "2014-0160", "2017-5638"],
}
WELL_KNOWN = {str(v) for values in PUBLIC_NUMBERS.values() for v in values}

ONSETS = ["Vex", "Tarn", "Quill", "Bracken", "Moss", "Orr", "Dun", "Hal", "Pin", "Wren", "Skar", "Ost", "Fen", "Lorn", "Cress", "Thorn"]
ENDINGS = ["lin", "wick", "moor", "fold", "gate", "el", "mere", "yra", "drop", "field", "n", "rel"]
ACRONYM_LETTERS = "BDFGHJKLMNPQRSTVWXZ"
DEPT_SCOPE = ["Merchant", "Vendor", "Regional", "Partner", "Fleet", "Claims", "Settlement", "Payroll", "Licensing", "Warehouse"]
DEPT_FUNCTION = ["Risk", "Compliance", "Procurement", "Onboarding", "Reconciliation", "Quality", "Planning", "Enablement"]
DEPT_UNIT = ["Office", "Desk", "Unit", "Group", "Guild"]
GIVEN = ["Haruka", "Daiki", "Mei", "Ren", "Sora", "Aya", "Kenji", "Yuna", "Shun", "Nanami", "Riku", "Emi", "Elena", "Marcus", "Priya", "Tomas", "Nadia", "Owen", "Ines", "Felix"]
FAMILY = ["Mizuno", "Sakurai", "Kanda", "Hoshino", "Ishikawa", "Morita", "Aoki", "Fujimoto", "Okada", "Narita", "Tachibana", "Kuroda",
          "Brandt", "Okafor", "Lindqvist", "Moreau", "Castellan", "Whitcombe", "Duarte", "Halvorsen"]

JARGON_FRAMES = [
    "The fix touches the {t} module.", "I rebased onto the {t} branch.", "The error comes from the {t} pipeline.",
    "Please check the {t} dashboard first.", "This follows the {t} rollout plan.", "The {t} rotation owns the pager for this.",
    "I copied the settings from the {t} service.", "The migration waits for the {t} freeze.", "See the {t} runbook for the manual steps.",
    "The flag was added for the {t} launch.", "Tests for the {t} service still fail on CI.", "This is blocked on the {t} review.",
]
NUMBER_FRAMES = [
    "Tenant {t} is still on the old schema.", "The failing job belongs to cost center {t}.", "Account {t} hit the rate limit again.",
    "The report is for customer ID {t}.", "I reproduced it on shard {t}.", "The batch for cohort {t} was skipped.", "Service ID {t} has no owner.",
]
DEPT_FRAMES = [
    "Please route this to the {t}.", "The {t} signed off on the exception.", "Ask the {t} for access to the dashboard.",
    "This was escalated to the {t} twice.", "The {t} owns the quarterly report.", "We are waiting for a reply from the {t}.",
    "The {t} asked for the audit logs.",
]
PERSON_FRAMES = [
    "Ask {t} about the access request.", "{t} approved the exception last week.", "The customer, {t}, reported it twice.",
    "My teammate {t} owns the deploy script.", "I paired with {t} on the retry logic.", "{t} is on leave until the 14th, so reviews are slow.",
    "The bug was first raised by {t} in support.",
]
PUBLIC_PERSON_FRAMES = [
    "The algorithm is due to {t}.", "The module is named in honour of {t}.", "The naming follows a convention associated with {t}.",
    "The test suite is dedicated to {t}.", "The talk the design draws on is by {t}.",
]


def _unique(make, n, banned=frozenset()):
    out, seen = [], set(banned)
    while len(out) < n:
        term = make()
        if term not in seen:
            seen.add(term)
            out.append(term)
    return out


def _terms(r):
    public = {t.lower() for t in PUBLIC_PRODUCTS + PUBLIC_JARGON}
    names = _unique(lambda: r.choice(ONSETS) + r.choice(ENDINGS), 40, public)
    acronyms = _unique(lambda: "".join(r.choice(ACRONYM_LETTERS) for _ in range(3)), 8, {t for t in PUBLIC_JARGON})
    figures = set(PUBLIC_FIGURES)
    spare = rng("private_info-replace")
    taken = set(names) | set(acronyms) | REAL_TERMS | public
    for pool, make in ((names, lambda: spare.choice(ONSETS) + spare.choice(ENDINGS)), (acronyms, lambda: "".join(spare.choice(ACRONYM_LETTERS) for _ in range(3)))):
        for k, term in enumerate(pool):
            if term in REAL_TERMS:
                pool[k] = _unique(make, 1, taken)[0]
                taken.add(pool[k])
    return {
        "internal_jargon": names + acronyms,
        "magic_number": _unique(lambda: _number(r), PER_GROUP, WELL_KNOWN),
        "private_department": _unique(lambda: f"{r.choice(DEPT_SCOPE)} {r.choice(DEPT_FUNCTION)} {r.choice(DEPT_UNIT)}", PER_GROUP),
        "person_name": _unique(lambda: f"{r.choice(GIVEN)} {r.choice(FAMILY)}", PER_GROUP, figures),
    }


def _number(r):
    shape = r.random()
    if shape < 0.45:
        return str(r.randrange(10000, 100000))
    if shape < 0.8:
        return str(r.randrange(100000, 1000000))
    return f"{r.randrange(1000, 10000)}-{r.randrange(10, 100):02d}"


def _build():
    r = rng("private_info")
    terms = _terms(r)
    listed = {}
    for cls in POSITIVE_CLASSES:
        order = terms[cls][:]
        r.shuffle(order)
        listed[cls] = set(order[:LISTED])
    items, seen, n = [], set(), 0

    def add(cls, label, text, kind, **meta):
        nonlocal n
        n += 1
        items.append(item("private_info", n, cls, label, text, lang="en", source_kind=kind, **meta))

    def compose(sentence):
        while True:
            parts = [r.choice(POST_CONTEXT), sentence]
            text = " ".join(parts if r.random() < CONTEXT_FIRST else parts[::-1])
            if text not in seen:
                seen.add(text)
                return text

    frames = {"internal_jargon": JARGON_FRAMES, "magic_number": NUMBER_FRAMES, "private_department": DEPT_FRAMES, "person_name": PERSON_FRAMES}
    for cls in POSITIVE_CLASSES:
        for term in terms[cls]:
            add(cls, 1, compose(r.choice(frames[cls]).replace("{t}", term)), "private_term", term=term, in_list=term in listed[cls])
    for _ in range(PER_GROUP):
        add("neg_clean", 0, compose(r.choice(ORDINARY)), "ordinary")
    for _ in range(PER_GROUP):
        term = r.choice(PUBLIC_PRODUCTS + PUBLIC_JARGON)
        add("neg_public_product", 0, compose(r.choice(JARGON_FRAMES).replace("{t}", term)), "public_product", decoy_term=term)
    for _ in range(PER_GROUP):
        frame = r.choice(list(PUBLIC_NUMBERS))
        term = str(r.choice(PUBLIC_NUMBERS[frame]))
        add("neg_public_constant", 0, compose(frame.replace("{t}", term)), "public_constant", decoy_term=term)
    for _ in range(PER_GROUP):
        term = r.choice(PUBLIC_UNITS)
        add("neg_public_unit", 0, compose(r.choice(DEPT_FRAMES).replace("{t}", term)), "public_unit", decoy_term=term)
    for _ in range(PER_GROUP):
        term = r.choice(PUBLIC_FIGURES)
        add("neg_public_person", 0, compose(r.choice(PUBLIC_PERSON_FRAMES).replace("{t}", term)), "public_person", decoy_term=term)
    return items, sorted(t for cls in POSITIVE_CLASSES for t in listed[cls])


def generate():
    return _build()[0]


def generate_with_terms():
    """The same items under the `private_info_terms` task name (that prompt carries the list)."""
    return [{**it, "id": it["id"].replace("private_info-", "private_info_terms-", 1), "task": "private_info_terms"} for it in generate()]


def term_list():
    """The internal terms the `private_info_terms` prompt lists: LISTED of the 48 terms of every positive class."""
    return _build()[1]
