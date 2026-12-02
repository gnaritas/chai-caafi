# Chai Caafi — deploy record (built 2026-12-02, t_d9d62a9d)

- Demo origin: https://chai-caafi-demo.up.railway.app (demo hosts carry noindex meta + X-Robots-Tag; indexing starts only at delivery on the owner's own domain)
- Railway: project bluebonnet-books-wine `c4a606c9-6c73-406b-b09c-f7b8f1bb16bd` (co-hosted service; account project cap hit 2026-11-23), service `chai-caafi` `ce17695c-545f-4a09-90eb-7c26109d17dd`, domain id `82529390-66ff-4ee3-b937-7194cbf9f53f`, first deploy `0e8d5235-945d-4140-a427-87f8786e3c3e` (SUCCESS).
- Railpack pin present (`railpack.json`, provider node + startCommand `node server.js`) — mandatory since 2026-12-01 config-as-code sunset; node proven serving: /healthz 200 `ok`, `x-robots-tag` header live, `/open?t=` → 200 image/gif 43B.
- GitHub: https://github.com/gnaritas/chai-caafi (public, main, no secrets; build scripts gen_pages.py + make_og.py ride in).
- Form relay: POST /contact → server.js → Brevo HTTP API (BREVO_API_KEY set on the service; xkeysib token from secrets/brevo_smtp_key.txt, extracted from "xkeysib" onward) → lane mailbox jarvis+websites@onsmalltalk.com; 303 → /thanks on success, 502 client-safe copy on failure. Proof 2026-12-02: MAILSENT `<202612021240.41811592113@smtp-relay.mailin.fr>`.
- Funnel lines canonical (URLSearchParams; OPEN only on /open; CLICK on utm_ requests; ISO ts).
- Pages (9): / · /menu · /chai-coffee-ashburn · /bites-ashburn · /baithak-ashburn · /contact · /privacy · /thanks · custom 404; sitemap 8 indexed-eligible paths; robots disallows /open + /pixel.gif.
- Local `_verify.py` PASS + live 200-walk 2026-12-02; render-sweep + vision battery: shots/v2 (see card t_d9d62a9d checkpoint comments for the vision results).
- Tier: T1 (6 core pages) → pitch at $249 founder rate (opening-week) + $39/mo optional care. Cannabis N/A; Stripe allowed (cafe).
- Owner email: chaicaafi@gmail.com — self-published on the shop's own domain body (https://www.chaicaafi.com/); Gmail MX.
- Teardown (if unpitchable): `railway service delete -s ce17695c-545f-4a09-90eb-7c26109d17dd` (serviceDelete only — NEVER project delete: the shell project hosts live sibling services), `gh repo delete gnaritas/chai-caafi --yes`, `rm -rf` the ~/sites + projects/websites/sites trees, `sites_agency_state.py delete deploy chai-caafi` + `delete service ce17695c-...` + export, ledger NO.
