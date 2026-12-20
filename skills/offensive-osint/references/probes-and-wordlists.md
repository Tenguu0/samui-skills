# Probes & Wordlists

> Reference for the `offensive-osint` skill (§16; split from the monolithic SKILL.md 2026-05-02). Copy-pasteable probe paths and wordlists, severity-annotated. Large tables and runnable recipes live in the detail files at the end — open them when a probe below hits or the engagement narrows to that surface.

Run order on a fresh target: prefix sweep (§16.24) and passive enum together → always-on HTTP checks (§16.5) and security headers (§16.4) on every alive webapp → API discovery (§16.1–16.2) → JS/endpoint extraction (§16.9–16.11) → buckets (§16.8), SSO/SAML (§16.6–16.7) → ports, fingerprints, email/DNS, origin, archive (detail files).

## 16.1 Swagger / OpenAPI discovery — 27 paths

Probe each on every alive webapp, GET (HEAD if rate-limited):

```
swagger.json, swagger.yaml, swagger/v1/swagger.json, swagger/v2/swagger.json,
swagger-ui.html, swagger-ui/, swagger-resources, api-docs, api-docs.json,
api/swagger, api/swagger.json, api/swagger-ui.html, api/v1/swagger.json,
api/v2/swagger.json, api/v3/api-docs, v2/api-docs, v3/api-docs, openapi.json,
openapi.yaml, openapi/v1, openapi/v3, docs, redoc, rapidoc, api/docs,
api/documentation, .well-known/openapi
```

- Spec reachable without auth → **HIGH** `LEAKY_API_SPEC` (full endpoint enumeration; often reveals undocumented internal APIs).
- Behind auth but open to any authenticated user → MEDIUM.

## 16.2 GraphQL discovery — 13 paths

```
graphql, graphiql, api/graphql, v1/graphql, v2/graphql, query, api/query, gql,
altair, playground, subscriptions, graphql/console, api/v1/graphql
```

Introspection POST body:

```json
{"operationName":"IntrospectionQuery","query":"query IntrospectionQuery { __schema { types { name kind fields { name type { name kind } } } queryType { name } mutationType { name } subscriptionType { name } } }"}
```

- Introspection returns schema without auth → **HIGH** `OPEN_GRAPHQL_API`.
- Field-suggestion errors ("did you mean") → MEDIUM: partial schema is re-derivable even with introspection off.
- Batched queries (`[...]` body) accepted → MEDIUM: rate-limit bypass; auth bypass via mixed batches.
- HTML containing `graphiql`, `playground`, `apollo studio`, or `altair` → GraphiQL UI exposed on prod.

## 16.5 Always-on HTTP checks — 15 paths

Run against every alive webapp regardless of Nuclei availability. Cheap, high signal.

| Path | Finding | Severity | Match logic |
|---|---|---|---|
| `/.git/config` | Exposed `.git` repo | **CRITICAL** | Body contains `[core]`, `[remote`, `repositoryformatversion` |
| `/.git/HEAD` | Exposed `.git/HEAD` | HIGH | Body matches `^ref:\s` |
| `/.env` | Exposed `.env` | **CRITICAL** | Multiline `^\s*[A-Z_][A-Z0-9_]*\s*=` |
| `/server-status` | Apache server-status | MEDIUM | Body contains `Apache Server Status` or matching title |
| `/server-info` | Apache mod_info | MEDIUM | Body contains `Apache Server Information` or matching title |
| `/.DS_Store` | Exposed `.DS_Store` | LOW | Byte signature `\x00\x00\x00\x01Bud1` |
| `/phpinfo.php`, `/info.php` | phpinfo() leak | HIGH | Body contains `phpinfo()`, `PHP Version`, or matching title |
| `/actuator/env` | Spring Boot env | **CRITICAL** | Body contains `"propertySources"`, `systemProperties`, `systemEnvironment` |
| `/actuator/heapdump` | Spring Boot heapdump | **CRITICAL** | HPROF magic bytes / large binary download |
| `/_cat/indices` | Elasticsearch open | HIGH | Returns index list |
| `/console` | Jenkins script console | HIGH | Body contains `Jenkins`/`Script Console` (curl recipe probes `/script`) |
| `/manager/html` | Tomcat Manager | HIGH | Body contains `Tomcat Web Application Manager` (401 = present, auth-gated) |
| `/wp-admin/install.php` | Orphaned WP install | LOW | Body contains `WordPress Installation` |
| `/.well-known/security.txt` | Disclosure policy | INFO | Parse contact + policy fields |

Also parse `/robots.txt` `Disallow:` paths — they become the next-tier wordlist for that target.

## 16.4 Missing security headers — 6 findings

Audit response headers on every alive webapp; each missing header is one finding.

| Header | Severity | On sensitive paths (`/login`, `/signin`, `/sso`, `/admin`, `/auth`) |
|---|---|---|
| `Strict-Transport-Security` | MEDIUM | **HIGH** |
| `Content-Security-Policy` | MEDIUM | MEDIUM (XSS mitigation gone) |
| `X-Frame-Options` | LOW | LOW (clickjacking; CSP `frame-ancestors` is the modern replacement) |
| `X-Content-Type-Options` | LOW | LOW (MIME-sniff XSS) |
| `Referrer-Policy` | INFO | INFO (outbound link leakage) |
| `Permissions-Policy` | INFO | INFO (feature-policy hardening) |

## 16.6–16.7 SAML metadata and SSO prefixes

SAML metadata paths: `/saml/metadata`, `/FederationMetadata/2007-06/FederationMetadata.xml`, `/federationmetadata/2007-06/federationmetadata.xml`, `/simplesaml/saml2/idp/metadata.php`, `/auth/saml2/metadata`. Reachable XML reveals `EntityID`, signing certs (often pinned → cert-reuse pivot), `SingleSignOnService` URL, `NameIDFormat`. Mark `MISCONFIG` LOW, or MEDIUM if it leaks internal hostnames or non-public certs.

SSO prefixes against the root domain and every sibling brand domain: `auth`, `login`, `sso`, `idp`, `iam`, `identity`, `accounts`, `oauth` (as `{prefix}.{domain}`). Probe `/.well-known/openid-configuration` on every alive subdomain regardless of prefix.

## 16.8 Cloud bucket permutation arsenal

Candidate = prefix + target-identifying stem + suffix.

- **6 prefixes:** `` (bare), `backup-`, `assets-`, `static-`, `dev-`, `prod-`
- **15 suffixes:** `` (bare), `-backup`, `-assets`, `-static`, `-media`, `-data`, `-uploads`, `-dev`, `-prod`, `-staging`, `-logs`, `-private`, `-public`, `-dump`, `-archive`
- **47 generic stems** (filter out unless combined with a target-identifying token): `www, mail, email, app, apps, web, webmail, ftp, cdn, static, assets, media, img, images, videos, download, downloads, upload, uploads, data, files, docs, support, help, kb, blog, news, dev, test, staging, stg, qa, uat, sandbox, preprod, preview, vpn, mx, smtp, imap, pop, dns, ns, ns1, ns2, mx1, mx2`

URL templates:

```
S3:    https://{candidate}.s3.amazonaws.com/
       https://{candidate}.s3-{region}.amazonaws.com/   (try us-east-1, us-west-2, eu-west-1, ap-southeast-1 first)
       https://s3.{region}.amazonaws.com/{candidate}/
GCS:   https://{candidate}.storage.googleapis.com/  ·  https://storage.googleapis.com/{candidate}/
Azure: https://{candidate}.blob.core.windows.net/
```

Probe HEAD first: 200/301 = exists, 403 = exists private, 404 = skip. On exists, GET root: XML/JSON object listing → **CRITICAL** `PUBLIC_CLOUD_BUCKET`; direct-URL object reads without listing → **HIGH** `PUBLIC_CLOUD_BUCKET_OBJECT_READ`.

## 16.9–16.11 JS discovery, endpoint extraction, internal-host leakage

Guess-paths on every alive webapp, in addition to scraped `<script src=...>`:

```
/main.js, /app.js, /bundle.js, /runtime.js, /index.js, /vendor.js,
/_next/static/_buildManifest.js, /_next/static/_ssgManifest.js,
/static/js/main.js, /static/js/bundle.js, /assets/index.js,
/static/js/main.<hash>.js   (hash discovery via 404 patterns)
```

For every JS found, also try `<jsfile>.map` — sourcemap leak is HIGH `INFO_DISCLOSURE`.

Endpoint extraction, three tiers in order on every JS body and `sourcesContent[]` blob:

```regex
Tier 1 generic quoted paths:  ['"`](/[A-Za-z0-9_\-./{}\[\]?=&%:]+)['"`]
Tier 2 API-ish (filter on 1): ['"`](/(?:api|graphql|gql|v\d+|swagger|openapi|rest|services|internal|admin|auth|oauth|user|users|account|accounts|search|export|upload|file|files|download|webhook|hooks|callback|admin)/[A-Za-z0-9_\-./{}\[\]?=&%:]+)['"`]
Tier 3 fully-qualified URLs:  \bhttps?://[A-Za-z0-9.\-]+\.[A-Za-z]{2,}(?::\d+)?[/A-Za-z0-9_\-./{}\[\]?=&%:#]*
```

Tier 1 is high-recall with many false positives — allowlist downstream. Dedup on `(method, normalized-path-template)`, replacing `/123/` with `/{id}/` etc.

Internal-host leakage regexes (JS bodies, sourcesContent, APK strings, manifests); each match is MEDIUM `INFO_DISCLOSURE`, aggregated per host — many matches on one internal subdomain seed a future internal phase:

```regex
RFC1918:   \b(?:10\.(?:\d{1,3}\.){2}\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.(?:\d{1,3})\.(?:\d{1,3})|192\.168\.(?:\d{1,3})\.(?:\d{1,3})|127\.(?:\d{1,3}\.){2}\d{1,3})\b
Internal:  \b[A-Za-z0-9][A-Za-z0-9\-]{0,62}\.(?:internal|corp|lan|intranet|local|prod|staging|dev|qa|test)\b
K8s DNS:   \b[A-Za-z0-9\-]+\.[A-Za-z0-9\-]+\.svc(?:\.cluster\.local)?\b
```

## 16.24 Common-prefix subdomain sweep (active, low-detectability)

Passive CT enumeration (crt.sh / VirusTotal / Subfinder) misses 20–40% of high-value subdomains: wildcard certs hide FQDNs, some hosts never got public certs (HTTP-only/self-signed), fresh hosts lag CT mirrors. Always pair passive with this active prefix probe — one A-record query per host, no port scan, no HTTP. In an internal smoke test it found `vpn.`, `api.`, `intranet.`, `staging.`, `support.`, `eapps.`, `eproc.`, `autodiscover.` that crt.sh missed or 502'd on. Passive and active are complementary, not alternatives.

High-yield prefixes, ordered by hit-rate:

```
www, mail, webmail, smtp, imap, pop, owa, autodiscover, ftp, sftp,
vpn, sslvpn, gateway, gp, globalprotect, citrix, fortinet, anyconnect,
api, app, apps, mobile, m,
portal, login, sso, idp, iam, identity, accounts, oauth, auth, adfs,
admin, manage, console, dashboard, cp, cpanel,
intranet, internal, hr, payroll, finance, sap, erp, crm, helpdesk, servicedesk,
support, help, kb, status, monitoring, grafana, kibana, prometheus,
docs, wiki, confluence, jira, bitbucket, gitlab, jenkins, sonar, nexus,
git, svn, repo, code,
dev, test, staging, stg, qa, uat, sandbox, preprod, preview, demo,
careers, jobs, vacancies, recruit, eapps,
shop, store, ecommerce, checkout, payments, pay, billing,
old, legacy, archive, backup, beta, v1, v2, classic,
cdn, static, assets, media, img, files, downloads, public,
ns, ns1, ns2, dns, mx, mx1, mx2,
zoom, teams, slack, lync, sip, voice, meet,
eproc, tender, tenders, suppliers, vendor, vendors, procurement, purchase
```

Per hit: IP → ASN lookup (§28.1) to confirm target-owned vs hosted; `vpn./gateway./gp./globalprotect./citrix.` → vendor fingerprint (§16.16, separate scope); `api./app.` → §16.1–16.10 probes; `staging./dev./uat.` → §16.5 checks (weaker auth, debug endpoints); `intranet./eapps./eproc.` → public-intranet finding, often MEDIUM (§40). Script variants (bash/dig, PowerShell, puredns) are in `probes-curl-recipes.md`.

## Surfaces covered in detail files

- **Ports (§16.3):** 44 services with severity and why an attacker cares; Shodan InternetDB (free, 1 req/sec) is the starting source, and a `vulns[]` entry escalates severity one tier with the CVE list in evidence. CRITICAL: 445 SMB, 2375 Docker, 3389 RDP, 6379 Redis, 9200 Elasticsearch, 27017 MongoDB.
- **Subdomain takeover (§16.12):** 27 providers with CNAME pattern + "available for claim" signature (GitHub Pages, Heroku, S3, Azure, Shopify, …). Signatures age — run SubdomainX or Subzy/Subjack against a freshly fetched fingerprint database for full detection.
- **Vendor fingerprints (§16.16):** 24 edge products (Citrix, F5, Cisco ASA, Ivanti, FortiGate, Palo Alto, VMware, Exchange, Confluence, GitLab, ScreenConnect, …) with fingerprint paths and known KEV CVEs; auto-fingerprint with Nuclei `http/technologies/` and `http/cves/`.
- **Cloud-native (§16.17):** 21 URL patterns (Lambda Function URL, Cloud Run, Vercel, Netlify, Workers/Pages, Heroku, Fly.io, …). Confirm public vs auth, check CORS; anonymous invocation of Lambda/Cloud Run/Functions is HIGH; static+functions hybrids expose `/api/*`.
- **Container/Kubernetes (§16.18):** Docker 2375/2376, K8s API 6443, kubelet 10250, etcd 2379, dashboard, Helm Tiller, with probe and severity; public registries to search and the per-image secret-scan workflow (§17).
- **CI/CD (§16.19):** Jenkins `/script`, GitLab, TeamCity, Argo CD, Drone, Bamboo, Spinnaker probes, plus GitHub Actions secret-leak anti-patterns (echoed secrets, unmasked env, `pull_request_target` fork checkout).
- **Doc/wiki leaks (§16.20):** Notion, Confluence, Trello, Miro, Figma, GitBook, ReadTheDocs and similar public-share patterns, with `site:` dorks.
- **Email security (§16.14):** SPF `include:` SaaS inference and `-all`/`~all`/`?all` posture, DMARC `p=none` = MEDIUM spoof-feasible, DKIM selector brute list and RSA-1024 = MEDIUM, BIMI, MTA-STS, TLS-RPT, DNSSEC, MX→IdP and DMARC-vendor inference, PowerShell parallel audit.
- **WHOIS/RDAP (§16.21) and DNS catalog (§16.22):** RDAP extraction, historical/reverse WHOIS pivots, full record dump, ~40 TXT verification tokens → SaaS tenancy, `autodiscover.` in Microsoft IP space as definitive M365 proof, CAA and SOA-serial analysis.
- **Origin/CDN bypass (§16.15):** CDN ranges/ASNs (Cloudflare, Akamai, Fastly, CloudFront), DNS history, cert-SAN pivot, favicon-hash and JARM Shodan pivots, Host-header validation, auxiliary subdomains that skip the CDN, email-bounce and CDN error-page leaks.
- **Wayback CDX (§16.23):** query filters, snapshot fetch/diff/save, archived-JS secret hunting, and the legacy pivot (`.asp/.php/.aspx/.jsp/.cgi/.cfm`, config extensions) when a pre-2015 server-rendered site has no archived JS.
- **Curl recipes (§16.13):** runnable one-liners for §16.5–16.8 and GraphQL, httpx bulk triage, and evidence saving with sha256. Defaults: `-sk -m 10`, body to `/tmp/r`, `-w '%{http_code}\n'`, `-A "Mozilla/5.0"` (change UA per persona). Read-only secret validators are canonical in `secret-validators.md` (§23), not repeated here.

## Detail Files

- `~/workspace/custom-skills/offensive-osint/references/probes-ports-and-platforms.md` — §16.3 ports, §16.12 takeover fingerprints, §16.16 vendor, §16.17 cloud-native, §16.18 container/K8s, §16.19 CI/CD, §16.20 doc/wiki leaks. Open with `muse.read` when fingerprinting a host, port, CNAME, or platform URL.
- `~/workspace/custom-skills/offensive-osint/references/probes-email-dns-whois.md` — §16.14 email security, §16.21 WHOIS/RDAP/historical, §16.22 DNS/TXT catalog. Open with `muse.read` for any domain-level DNS, spoofability, or tenancy-inference work.
- `~/workspace/custom-skills/offensive-osint/references/probes-origin-and-archive.md` — §16.15 origin/CDN bypass, §16.23 Wayback CDX. Open with `muse.read` when the target is behind a CDN or when mining archived URLs/JS.
- `~/workspace/custom-skills/offensive-osint/references/probes-curl-recipes.md` — §16.13 curl/httpx recipes, evidence saving, §16.24 prefix-sweep scripts. Open with `muse.read` when running probes by hand.
