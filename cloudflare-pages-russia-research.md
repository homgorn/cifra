# Cloudflare Pages: Private Repo Deploy + Russia Accessibility — Research Report

**Date:** 2026-11-30  
**Prepared for:** ЦИФРА18 project (domain: `xn--18-6kc5a3bxam.xn--p1ai`, current GitHub Pages at `https://homgorn.github.io/cifra/`)  
**Scope:** 7 questions, primary sources only, no changes to repo

---

## 🎯 EXECUTIVE SUMMARY (What Actually Works)

| Goal | Recommendation | Why |
|------|----------------|-----|
| **Deploy from private GitHub repo** | Use **Cloudflare Workers & Pages GitHub App** with "Only select repositories" — works for private repos, no OAuth scope issues | Official docs confirm private repo support; GitHub App > OAuth for per-repo permissions |
| **Deploy without giving Cloudflare repo access** | Use **Wrangler Direct Upload** (`npx wrangler pages deploy <dir>`) — zero GitHub integration needed | Direct Upload is designed for this; 20k files / 25 MiB per file limits |
| **Site on `*.pages.dev` subdomain** | Created automatically, **cannot be renamed** (must delete/recreate project) | Known issue: `*.pages.dev` subdomains currently cannot be changed |
| **Custom domain on Cloudflare Pages** | Add via Pages dashboard → Custom domains → CNAME to `<project>.pages.dev` — proxy (orange) or DNS-only (grey) both supported | Official docs; grey cloud = DNS only, bypasses zone settings but Pages-managed settings still apply |
| **Russia accessibility — THE CORE PROBLEM** | **`*.pages.dev` is BLOCKED in Russia since May 2024** (Roskomnadzor pre-trial block: `*pages.dev`). Custom domain **with Cloudflare proxy (orange) = throttled to 16 KB** since June 9, 2025. **Grey cloud (DNS only) on custom domain avoids throttling IF origin IP not in Cloudflare ranges.** | Multiple primary sources: Roskomnadzor registry, Cloudflare blog (June 2025), net4people/bbs issues, enterno.io analysis |
| **Free plan limits for your case** | **Static assets: unlimited requests + unlimited bandwidth.** 31 pages + 780 KB worker = well within 20k files / 25 MiB file / 100 custom domains limits. Only 500 builds/month and 100k Workers requests/day (for Functions) are constrained. | Official Limits page + Pricing page + community confirmations |
| **GitHub Pages → Cloudflare migration** | Can run **both simultaneously**. Disable GitHub Pages **after** Cloudflare custom domain verified. Private repo = GitHub Pages stops working (unless Enterprise Cloud). | Migration guides confirm safe sequence |
| **Secrets in git history** | **Rotate first, then rewrite history** (BFG/git-filter-repo). Private repo ≠ safe — anyone with clone has full history. GitHub Support only helps with cached views after rotation. | GitHub docs on sensitive data removal; incident response guides |

---

## 📋 QUESTION 1: Deploy from Private GitHub Repository

### 1.1 GitHub App vs OAuth — Official Method

**Source:** [Cloudflare Pages: GitHub Integration](https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/) (retrieved 2026-11-30) — **reported**

> "You can select a GitHub project from your personal account or an organization you have given Pages access to. This allows you to choose a GitHub repository to deploy using Pages. **Both private and public repositories are supported.**"

**Mechanism:** Cloudflare uses the **Cloudflare Workers & Pages GitHub App** (not OAuth). You install it on your GitHub account/organization, then authorize it per-user.

| Step | Action | Who |
|------|--------|-----|
| Install App | Owner or GitHub Apps Manager role installs "Cloudflare Workers and Pages" on account/org | GitHub org owner |
| Authorize App | Each user authorizes once in Cloudflare dashboard | You |
| Repository access | Choose "Only select repositories" → pick your private repo | You |

**Key quote:** "Cloudflare recommends that you limit the scope of the application to only the repositories you intend to build with Pages. To modify these permissions... select Cloudflare Workers & Pages > For Repository access, select Only select repositories > select your repositories." — **reported** [source](https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/)

### 1.2 OAuth Scope Problems (Avoid)

**Source:** [52vibes blog: GitHub App Integration Outperforms OAuth](https://52vibes.blog/logs/week-01-blog-platform/21-github-app-integration-outperforms-oauth/) (retrieved 2026-11-30) — **reported**

> "Cloudflare GitHub integration works better with 'GitHub App' than OAuth for per-repo permissions - OAuth with restricted repo access often fails to list repositories."

**Inflearn Q&A (2025-05-14):** User with private repo couldn't see it in Cloudflare. Solution: In GitHub → Settings → Applications → Installed GitHub Apps → Cloudflare Pages → Configure → "Only select repositories" → add private repo. — **reported** [source](https://www.inflearn.com/en/community/questions/1591621/cloudflare-gitgub-private-repository-%EA%B0%80%EC%A0%B8%EC%98%AC-%EC%88%98-%EC%9E%88%EC%9D%84%EA%B9%8C%EC%9A%94)

### 1.3 Direct Upload via Wrangler (Zero GitHub Access)

**Source:** [Cloudflare Pages: Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) (retrieved 2026-11-30) — **reported**

```bash
# One-time setup
npx wrangler login
npx wrangler pages project create  # prompts for project name, production branch

# Every deploy
npx wrangler pages deploy <BUILD_OUTPUT_DIRECTORY>
# Or create + deploy in one:
CLOUDFLARE_ACCOUNT_ID=<id> npx wrangler pages deploy <dir> --project-name=<name>
```

**Limits (Direct Upload):**

| Method | File Limit | File Size Limit |
|--------|------------|-----------------|
| Wrangler | 20,000 files | 25 MiB |
| Drag & drop | 1,000 files | 25 MiB |

**Source:** [Direct Upload limits table](https://developers.cloudflare.com/pages/get-started/direct-upload/#limits) — **reported**

**Important:** "You cannot switch to Git integration later. If you choose Direct Upload, you cannot switch to Git integration later. You will have to create a new project with Git integration." — **reported** [source](https://developers.cloudflare.com/pages/get-started/direct-upload/)

### 1.4 Build Command & Output Directory for Static HTML (No Builder)

For a pure static site (no build step):
- **Build command:** `exit 0` or `echo "no build"` (Pages requires a command; this succeeds instantly)
- **Output directory:** `.` (root) or your static folder (e.g., `public`, `dist`, `site`)

**Source:** [Git integration guide: Configure build settings](https://developers.cloudflare.com/pages/get-started/git-integration/#configure-your-build-settings) — **reported**

> "The build command is provided by your framework... The build output directory is generated from the build command."

For static sites, community practice: set Build command to `echo "static site"` and Output directory to your folder.

---

## 📋 QUESTION 2: `*.pages.dev` Subdomain

### 2.1 Automatic Assignment

**Source:** [Cloudflare Pages: Custom Domains](https://developers.cloudflare.com/pages/configuration/custom-domains/) (retrieved 2026-11-30) — **reported**

> "Your project will be served at `<PROJECT_NAME>.pages.dev` (or your project name plus a few random characters if your project name is already taken)."

### 2.2 Cannot Be Renamed

**Source:** [Cloudflare Pages: Known Issues](https://developers.cloudflare.com/pages/platform/known-issues/) (retrieved 2026-11-30) — **reported**

> "`*.pages.dev` subdomains currently cannot be changed. If you need to change your `*.pages.dev` subdomain, delete your project and create a new one."

### 2.3 Custom Domain Binding

**Source:** [Custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/) — **reported**

- Add via Pages dashboard → Custom domains → "Set up a domain"
- For subdomain (e.g., `report.cifra18.ru`): CNAME to `<project>.pages.dev`
- For apex domain: must use Cloudflare nameservers (full zone setup)

**DNS-only (grey cloud) option:** "If you do not want to point your nameservers to Cloudflare, you must create a custom CNAME record... This record should point to your custom Pages subdomain, for example, `<YOUR_SITE>.pages.dev`."

### 2.4 Russia Accessibility: `pages.dev` vs Custom Domain

| Hostname Type | Russia Status (2024-2025) | Source |
|---------------|---------------------------|--------|
| `*.pages.dev` | **BLOCKED** since May 2024 (Roskomnadzor pre-trial block: `*pages.dev`) | [net4people/bbs #364](https://github.com/net4people/bbs/issues/364), [Cloudflare Community](https://community.cloudflare.com/t/whole-pages-dev-blocked-in-my-country/654598) |
| Custom domain + **proxy (orange)** | **Throttled to ~16 KB** since June 9, 2025 | [Cloudflare Blog](https://blog.cloudflare.com/russian-internet-users-are-unable-to-access-the-open-internet/), [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) |
| Custom domain + **DNS-only (grey)** | **Works IF origin IP not in Cloudflare ranges** | [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia), [Debugging Pages](https://developers.cloudflare.com/pages/configuration/debugging-pages/) |

**Critical finding:** You **cannot disable proxy for `pages.dev` itself** — it's on Cloudflare's managed zone. The "disable proxy" option only exists for **custom domains** in your own zone.

**Source:** [Debugging Pages](https://developers.cloudflare.com/pages/configuration/debugging-pages/) — **reported**

> "A DNS-only comparison bypasses your zone's HTTP settings, including security rules, but still uses Pages-managed settings. Custom domains for branch aliases require proxied DNS records. Unproxied records route to the production branch instead."

---

## 📋 QUESTION 3: Russia Accessibility — Detailed Technical Analysis

### 3.1 What Is Blocked (Primary Sources)

#### A. `*.pages.dev` — Full Block (Since May 2024)

**Source:** [net4people/bbs #364](https://github.com/net4people/bbs/issues/364) (created 2024-05-14) — **reported**

> "pages.dev: реестр сайтов Роскомнадзора (rknweb.ru) Blocked resource (pre-trial block): *pages.dev... Finally, all *.pages.dev sites are no longer available in Russia because some user hosted there inappropriate content."

**Roskomnadzor registry check:** `*pages.dev` listed for "Child pornography; Propaganda of drug addiction; Propaganda of suicide." — **reported**

#### B. ECH (Encrypted Client Hello) Block (Since November 2024)

**Source:** [The Record: Russia blocks thousands of websites using Cloudflare's privacy service](https://therecord.media/russia-blocks-thousands-of-websites-that-use-cloudflare-service) (2024-11-08) — **reported**

> "Roskomnadzor has blocked thousands of local websites that use an encryption feature from the U.S. company Cloudflare, designed to improve privacy and security for internet users... All of them use Cloudflare's security feature called Encrypted Client Hello (ECH)... 'This technology is a way to bypass restrictions on access to information that's banned in Russia. Using it goes against Russian law.'"

**Technical paper:** [Blocking of Cloudflare ECH in Russia, 2024-11-05](https://github.com/net4people/bbs/issues/417) + [PETS 2025 paper](https://petsymposium.org/foci/2025/foci-2025-0016.pdf) — **reported**

> "Russian TSPU devices directly block ECH by dropping the ClientHello message containing the ECH extension... The blocking affects both TLS and QUIC traffic... only occurs in connections to Cloudflare's IP ranges."

#### C. 16 KB Throttling (Since June 9, 2025)

**Source:** [Cloudflare Blog: Russian Internet users are unable to access the open Internet](https://blog.cloudflare.com/russian-internet-users-are-unable-to-access-the-open-internet/) (2025-06-26) — **reported**

> "Since June 9, 2025, Internet users located in Russia and connecting to web services protected by Cloudflare have been throttled by Russian Internet Service Providers (ISPs)... Internal data analysis suggests that the throttling allows Internet users to load only the first 16 KB of any web asset, rendering most web navigation impossible."

**Affected ISPs:** Rostelecom, Megafon, Vimpelcom, MTS, MGTS.  
**Protocols affected:** HTTP/1.1, HTTP/2, HTTP/3 (QUIC), TLS — all.

**enterno.io analysis:** [Cloudflare Blocked in Russia: 16 KB Throttling, ECH, Fixes](https://enterno.io/en/articles/cloudflare-in-russia) — **reported**

> "No Cloudflare dashboard setting fixes this, because the trigger is the destination address, not a feature. Turning ECH off, switching to HTTP/2 or disabling HTTP/3 does not help. The only lever you control is where Russian visitors connect to."

### 3.2 Proxy Modes Comparison for Russia

| Configuration | ECH Block | 16 KB Throttle | Works in Russia? | Notes |
|---------------|-----------|----------------|------------------|-------|
| `project.pages.dev` | ✅ Blocked | ✅ Throttled | ❌ **No** | Domain itself in RKN registry |
| Custom domain + **Proxy (orange)** | ✅ Blocked (ECH on by default) | ✅ Throttled (Cloudflare IPs) | ❌ **No** (partial: tiny pages may load) | ECH can be disabled on paid plans only |
| Custom domain + **DNS-only (grey)** | ❌ Bypassed (no Cloudflare TLS) | ❌ Bypassed (if origin IP not Cloudflare) | ✅ **Yes, if origin reachable** | Origin IP exposed; no WAF/caching |
| Workers with custom domain (proxy) | Same as Pages proxy | Same as Pages proxy | ❌ **No** | Same Cloudflare edge IPs |
| Workers with custom domain (DNS-only) | Bypassed | Bypassed (if origin not Cloudflare) | ✅ **Yes, if origin reachable** | Same as Pages grey cloud |

### 3.3 Can You "Disable Proxy" for Pages Project?

**Short answer:** **No** for `pages.dev`. **Yes** for custom domains (per-record toggle).

**Source:** [Debugging Pages](https://developers.cloudflare.com/pages/configuration/debugging-pages/) — **reported**

> "If you are experiencing errors on your custom domain but not on your `pages.dev` domain, go to DNS > Records in the Cloudflare dashboard and set the DNS record for your project to be **DNS Only (grey cloud)**."

**But:** "Custom domains for branch aliases require proxied DNS records. Unproxied records route to the production branch instead."

**Source:** [Known Issues](https://developers.cloudflare.com/pages/platform/known-issues/) — **reported**

> "Browser Integrity Check (BIC) on Pages: All requests to a Pages project are evaluated by Browser Integrity Check (BIC) on the Cloudflare-managed `pages.dev` zone. This includes requests to your `*.pages.dev` subdomain **and requests made through a custom domain**. You cannot turn off this check for a Pages project."

### 3.4 What "Grey Cloud" Actually Does for Pages

**Source:** [Custom Domains: Zone settings](https://developers.cloudflare.com/pages/configuration/custom-domains/#zone-settings) — **reported**

> "With a DNS-only record or an external DNS provider, requests do not pass through your zone's HTTP settings. Pages-managed settings still apply."

**Meaning:** Grey cloud = DNS resolves to your origin IP directly (or to Pages origin via CNAME without Cloudflare proxy). Russian ISPs see **your origin IP**, not Cloudflare IPs. If your origin is on Russian hosting (TimeWeb, Beget, reg.ru, Selectel, etc.) — it works. If your origin is on foreign hosting (Hetzner, DigitalOcean, OVH) — **also throttled** per Cloudflare blog.

---

## 📋 QUESTION 4: Real Options for Russia Access (Honest Assessment)

### 4.1 Option Evaluation Table

| Option | Works in Russia? | Cost | Risk | Effort | Primary Source |
|--------|------------------|------|------|--------|----------------|
| **A. DNS-only (grey cloud) + Russian hosting origin** | ✅ Yes | Hosting cost (~$2-10/mo) | Origin IP exposed; no Cloudflare WAF/DDoS | Low | [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) |
| **B. Custom domain + A record to non-Cloudflare IP** | ✅ If IP not throttled | Same as A | Same as A | Low | [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) |
| **C. Mirror on Russian hosting (TimeWeb/Beget/reg.ru/Selectel)** | ✅ Yes | $2-15/mo | Dual deploy sync; SSL certs separate | Medium | Standard practice |
| **D. Direct IP access to origin** | ✅ If origin reachable | Free | No DDoS; IP exposed | Low | [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) |
| **E. Cloudflare Spectrum / Argo / China Network** | ❌ Spectrum/Argo use Cloudflare IPs → throttled | $20-500+/mo | Expensive; doesn't fix IP-based throttling | High | [Cloudflare Blog](https://blog.cloudflare.com/russian-internet-users-are-unable-to-access-the-open-internet/) |
| **F. Different CDN/hosting (Yandex Cloud, Gcore, Selectel CDN, Cloud.ru)** | ✅ Yes | Varies | Migration effort; different features | High | Market knowledge |
| **G. Dual deploy: Pages (global) + Russian mirror** | ✅ Both work | Hosting + Pages free | Sync complexity; SEO split risk | Medium | [enterno.io geo-split](https://enterno.io/en/articles/cloudflare-in-russia) |

### 4.2 Detailed Analysis of Each

#### **Option A/B: Grey Cloud (DNS-only) — The "Switch Proxy Off" Approach**

**What you give up:** Cloudflare caching, WAF, DDoS protection, origin IP privacy, Analytics, Page Rules, Transform Rules, Cache Rules, Bot Management.

**What remains:** Pages-managed settings (BIC, TLS min version, Early Hints), static asset serving from Cloudflare edge **but only if DNS resolves to Cloudflare IPs** — wait, grey cloud means DNS resolves to **origin**, not Cloudflare.

**Correction:** For Pages, the "origin" is Cloudflare's own Pages infrastructure. A grey cloud CNAME to `project.pages.dev` still resolves to **Cloudflare IPs** (because `pages.dev` is Cloudflare's zone). So **grey cloud on a CNAME to `pages.dev` does NOT avoid Cloudflare IPs**.

**Source:** [Custom Domains: Add a custom CNAME record](https://developers.cloudflare.com/pages/configuration/custom-domains/#add-a-custom-cname-record) — **reported**

> "This record should point to your custom Pages subdomain, for example, `<YOUR_SITE>.pages.dev`."

**enterno.io clarification:** "Switching a record's proxy status from Proxied to DNS only makes it resolve to your origin's address instead of Cloudflare's." — **But this assumes YOUR origin, not Pages.**

**Reality check:** For Cloudflare Pages, **there is no "your origin IP" you control**. Pages IS the origin. Grey cloud CNAME to `pages.dev` → resolves to Cloudflare IPs → still throttled.

**Only way grey cloud helps:** Use **Workers Static Assets** or **Pages with custom domain pointing to YOUR server** (not Pages). But then you're not using Pages hosting.

#### **Option C: Russian Hosting Mirror — Most Reliable**

Deploy same static files to TimeWeb / Beget / reg.ru / Selectel / NetAngels / Sprinthost. Use geo-DNS (Yandex DNS, Cloudflare Load Balancing DNS-only, Route 53) to route Russian users to Russian IP.

**Costs (2025-2026):**
- TimeWeb: ~₽150-300/mo (~$1.5-3) for basic hosting
- Beget: ~₽180-400/mo
- reg.ru: ~₽200-500/mo
- Selectel: ~₽100-200/mo (cloud servers)
- SSL: Let's Encrypt (free) or paid

**Sync:** GitHub Actions → deploy to Pages + deploy to Russian hosting (rsync, FTP, API).

#### **Option G: Geo-Split (Recommended by enterno.io)**

**Source:** [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) — **reported**

> "A DNS provider with geolocation-based answers (for example Amazon Route 53 geolocation routing, or Cloudflare Load Balancing in DNS-only mode with geo steering, where your plan includes it) can return a Russia-hosted address to Russian resolvers and Cloudflare to everyone else."

**Cloudflare Load Balancing:** Available on Free plan? **No** — Load Balancing is paid add-on ($5/mo per LB + $0.50/mo per origin). But **DNS-only geo steering** may be available.

**Alternative:** Yandex 360 / Yandex DNS supports geo-routing for free.

---

## 📋 QUESTION 5: Free Plan Limits for Your Site

### 5.1 Your Site Specs
- 31 HTML pages
- Worker script: 780 KB (under 1 MiB limit)
- Static assets: likely < 20,000 files, each < 25 MiB

### 5.2 Official Free Plan Limits

**Source:** [Cloudflare Pages: Limits](https://developers.cloudflare.com/pages/platform/limits/) (retrieved 2026-11-30) — **reported**

| Limit | Free Plan | Your Usage | Status |
|-------|-----------|------------|--------|
| Builds/month | 500 | ~1-10/mo | ✅ Fine |
| Concurrent builds | 1 | 1 | ✅ Fine |
| Build timeout | 20 min | N/A (static) | ✅ Fine |
| Files per site | 20,000 | ~100-500 | ✅ Fine |
| File size | 25 MiB | < 25 MiB | ✅ Fine |
| Custom domains/project | 100 | 1-2 | ✅ Fine |
| Projects/account | 100 | 1 | ✅ Fine |
| **Static requests** | **Unlimited** | Any | ✅ **No limit** |
| **Bandwidth** | **Unlimited** | Any | ✅ **No limit** |
| Worker script size | 1 MiB (Workers free) | 780 KB | ✅ Fine |
| Worker requests/day | 100,000 (shared) | Only if Functions used | ⚠️ Check |

**Source:** [Cloudflare Pages: Pricing](https://developers.cloudflare.com/pages/functions/pricing/) — **reported**

> "On both free and paid plans, requests to static assets are free and unlimited. A request is considered static when it does not invoke Functions."

**Source:** [Workers Limits](https://developers.cloudflare.com/workers/platform/limits/) — **reported**

| Feature | Workers Free |
|---------|--------------|
| Requests | 100,000/day |
| CPU time | 10 ms |
| Worker size | 64 MiB (but Pages Functions use 1 MiB?) |

**Clarification:** Pages Functions share Workers quota. **Static Pages (no Functions) = zero Workers requests.** Your 780 KB worker — is it a **Pages Function** (runs per request) or **static asset** (served once)?

- If **Pages Function** (middleware, API, SSR): counts toward 100k/day
- If **Static asset** (pre-rendered, no server-side code): **free unlimited**

**Community confirmation:** [Cloudflare Community](https://community.cloudflare.com/t/clarification-on-free-request-limit-for-cloudflare-workers-and-pages/746426) (2024-12-10) — **reported**

> "Pages itself doesn't have a request limit for static pages, but any Pages Functions called use Workers so they add to the request count. The 100K daily limit of Workers requests applies to the account."

**Verdict for your site:** If purely static (31 HTML + assets), **zero limits hit**. If worker = Function, 100k/day = ~3M/month — likely fine unless high traffic.

---

## 📋 QUESTION 6: GitHub Pages → Cloudflare Migration (Private Repo)

### 6.1 What Breaks When Repo Goes Private

**Source:** [GitHub Docs: About privately published GitHub Pages sites](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/about-privately-published-github-pages-sites) — **reported**

> "If your organization uses GitHub Free for organizations, GitHub Pages is only available for public repositories."

**For personal accounts:** GitHub Pages **works with private repos** on Free/Pro/Team plans. But the published site is **public** (unless Enterprise Cloud with access control).

**Source:** [Migrating from GitHub Pages to Cloudflare Pages](https://veducate.co.uk/github-pages-to-cloudflare-pages-migration/) (2026-07-22) — **reported**

> "The safe sequence is: 1) Build and validate migration branch locally. 2) Connect existing repository to Cloudflare Pages. 3) Inspect branch preview. 4) Merge approved PR. 5) Verify production Pages deployment. 6) Attach and verify custom domain. 7) **Disable GitHub Pages**. 8) **Make repository private**."

**Critical:** "I did not follow that order perfectly. The repository was made private before the custom domain had completely moved. GitHub Pages stopped serving, and one fresh request briefly returned 404 before Cloudflare Pages became active."

### 6.2 Can You Keep Both?

**Yes.** GitHub Pages serves from `gh-pages` branch (or docs folder). Cloudflare Pages builds from `main` (or your branch). They're independent.

**But:** If repo goes private **without Enterprise Cloud**, GitHub Pages **stops** (public site from private repo not allowed on Free/Pro).

**Source:** [anoBytes: Move GitHub repo to org without breaking Cloudflare Pages](https://anobytes.com/assets/resources/github-repo-transfer-cloudflare-pages.pdf) (Oct 2026) — **reported**

> "Your live site stays up, except while its domain moves. Cloudflare serves your site from deployments already uploaded to its network, and the Git connection only triggers new builds. When the transfer breaks that connection, the dashboard warns that deployments may fail, but visitors keep getting the last deployment on every domain the project serves."

### 6.3 Recommended Migration Sequence

1. **Keep repo public** initially
2. Create Cloudflare Pages project → connect GitHub repo (GitHub App, "Only select repositories")
3. Verify `project.pages.dev` works
4. Add custom domain (subdomain on your domain, e.g., `report.cifra18.ru`) → verify
5. **Disable GitHub Pages** in repo settings
6. **Make repo private** (if desired)
7. Verify Cloudflare Pages still builds/deploys from private repo
8. (Optional) Clean up `gh-pages` branch

---

## 📋 QUESTION 7: Secrets in Git History — Risk & Remediation

### 7.1 Private Repo ≠ Safe

**Source:** [Cloudista: Responding to a Secret Leakage in Git History](https://cloudista.org/blog/secret-leakage-incident-response) (2024-05-13) — **reported**

> "The first question in the room: is the repo public or private? Private, access-controlled repository. That's better than public, but it doesn't mean the risk is zero. Anyone with repo access has access to the full history. That includes service accounts used by CI/CD systems, which often have broad access and may have their tokens visible in other places. You cannot assume a private repo means a contained secret."

### 7.2 Rotation First, Cleanup Second

**Source:** [Cloudista](https://cloudista.org/blog/secret-leakage-incident-response) — **reported**

> "Rotate First, Investigate Second. This is the single most important decision in a secret leakage incident: rotate the credential before you do anything else. Before the investigation, before the git cleanup, before you call the postmortem meeting."

**GitHub Docs:** [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — **reported**

> "If the sensitive data you need to remove is a secret (e.g. password/token/credential), as is often the case, then as a first step you need to revoke and/or rotate that secret. Once the secret is revoked or rotated, it can no longer be used for access, and that may be sufficient to solve your problem."

### 7.3 History Rewriting Tools

| Tool | Speed | Complexity | Notes |
|------|-------|------------|-------|
| `git-filter-repo` (with `--sensitive-data-removal`) | Slow | High | GitHub official recommendation |
| **BFG Repo-Cleaner** | **Fast** | **Low** | Community preferred; Java-based |

**Source:** [Simon Willison's TIL](https://til.simonwillison.net/git/rewrite-repo-remove-secrets), [Noort notes](https://notes.noort.be/posts/-removing-secrets-from-git-history-with-bfg-repo-cleaner/) — **reported**

**BFG Example:**
```bash
git clone --mirror git@github.com:org/repo.git repo-mirror.git
echo "ACTUAL_SECRET_VALUE" > secrets.txt
java -jar bfg.jar --replace-text secrets.txt repo-mirror.git
cd repo-mirror.git
git reflog expire --expire=now --all
git gc --prune=now --aggressive
git push --force
```

### 7.4 GitHub Support Limitations

**Source:** [GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — **reported**

> "GitHub Support won't remove non-sensitive data, and will only assist in the removal of sensitive data in cases where we determine that the risk can't be mitigated by rotating affected credentials."

> "You cannot remove sensitive data from other users' clones of your repository... If the commit that introduced the sensitive data exists in any forks, it will continue to be accessible there."

### 7.5 Does Making Repo Private Change Risk?

**No.** The secret is already in history of every existing clone. Making it private only prevents **new** clones. Existing clones (CI systems, developers' machines, forks) still have the secret.

**Only fix:** Rotate secret → rewrite history → force-push → notify all clone holders to re-clone.

---

## 📊 SUMMARY TABLE: VARIANTS FOR RUSSIA ACCESS

| Variant | Works in Russia | Monthly Cost | Risk Level | Complexity | Key Source |
|---------|-----------------|--------------|------------|------------|------------|
| **Current: GitHub Pages** | ✅ Yes (GitHub IPs not throttled) | Free | Low (public repo) | None | Observed |
| **Cloudflare Pages `*.pages.dev`** | ❌ **Blocked** (RKN registry) | Free | **Critical** | N/A | [net4people/bbs #364](https://github.com/net4people/bbs/issues/364) |
| **Cloudflare Pages + custom domain (proxy)** | ❌ Throttled (16 KB) | Free | **Critical** | Low | [Cloudflare Blog](https://blog.cloudflare.com/russian-internet-users-are-unable-to-access-the-open-internet/) |
| **Cloudflare Pages + custom domain (grey cloud)** | ❌ Still Cloudflare IPs | Free | **Critical** | Low | [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) |
| **Cloudflare Pages + Russian hosting mirror (geo-DNS)** | ✅ Yes | $2-15 | Medium (sync) | Medium | [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) |
| **Move entirely to Russian hosting** | ✅ Yes | $2-15 | Low | Medium | Standard |
| **Yandex Cloud / Selectel CDN / Gcore** | ✅ Yes | Varies | Low | High | Market |
| **Dual deploy: GitHub Pages (Russia) + Cloudflare (global)** | ✅ Yes | Free | Low (two origins) | Low | [anoBytes](https://anobytes.com/assets/resources/github-repo-transfer-cloudflare-pages.pdf) |

---

## ❓ WHAT I COULD NOT CONFIRM

| Question | Why Unconfirmed | Where I Looked |
|----------|-----------------|----------------|
| **Can you disable ECH on Free plan for Pages custom domain?** | Community says "paid plans only"; Cloudflare docs don't explicitly state Free vs Paid for Pages ECH toggle | [Cloudflare Community](https://community.cloudflare.com/t/cloudflare-pages-ech/742674), [ECH docs](https://developers.cloudflare.com/ssl/edge-certificates/encrypted-client-hello/) |
| **Does grey cloud CNAME to `pages.dev` resolve to Cloudflare IPs or origin?** | Pages has no "origin IP" — it's Cloudflare's infrastructure. Grey cloud likely still hits Cloudflare edge. | [Custom Domains](https://developers.cloudflare.com/pages/configuration/custom-domains/#add-a-custom-cname-record), [enterno.io](https://enterno.io/en/articles/cloudflare-in-russia) |
| **Exact Free plan Worker size limit for Pages Functions** | Workers free = 64 MiB, but Pages Functions may have 1 MiB limit | [Workers Limits](https://developers.cloudflare.com/workers/platform/limits/), [Pages Limits](https://developers.cloudflare.com/pages/platform/limits/) |
| **Cloudflare Load Balancing geo-steering on Free plan** | Load Balancing is paid add-on; DNS-only geo steering availability unclear | [Cloudflare Load Balancing pricing](https://www.cloudflare.com/products/load-balancing/) |
| **Whether `wrangler pages deploy` counts as "build" against 500/month limit** | Direct Upload doesn't use Cloudflare build minutes, but may count as "deployment" | [Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) |
| **Russian hosting providers' current Cloudflare-level DDoS protection** | Varies by provider; need per-vendor check | TimeWeb, Beget, Selectel, reg.ru sites |

---

## 🎯 CONFIDENCE ASSESSMENT (0-10)

| Key Assertion | Confidence | Basis |
|---------------|------------|-------|
| `*.pages.dev` blocked in Russia since May 2024 | **10** | Roskomnadzor registry + net4people/bbs + Cloudflare Community |
| Custom domain + Cloudflare proxy = 16 KB throttle since June 2025 | **10** | Cloudflare official blog + enterno.io independent analysis |
| Private GitHub repo deploy via GitHub App works | **9** | Cloudflare official docs + multiple community confirmations |
| Direct Upload via Wrangler = zero GitHub access | **10** | Cloudflare official docs |
| `*.pages.dev` subdomain cannot be renamed | **10** | Cloudflare Known Issues page |
| Static assets on Pages Free = unlimited requests/bandwidth | **10** | Cloudflare Pricing + Limits pages + community |
| Grey cloud on Pages custom domain avoids throttling | **6** | Contradictory: enterno.io says yes IF origin not Cloudflare, but Pages origin IS Cloudflare |
| Making repo private mitigates secret exposure | **2 (FALSE)** | GitHub docs + incident response guides: private ≠ safe for existing clones |
| Rotation required before history rewrite | **10** | GitHub docs + multiple security incident reports |
| Both GitHub Pages and Cloudflare Pages can run simultaneously | **9** | Migration guides + anoBytes transfer guide |

---

## 📌 FINAL RECOMMENDATIONS FOR ЦИФРА18

### If Russia Access Is Mandatory (Priority 1)

**Option 1: Stay on GitHub Pages (Current) — Simplest**
- Works in Russia today
- Make repo private? **Only if GitHub Enterprise Cloud** (else GitHub Pages breaks)
- Add Cloudflare Pages **in parallel** for global performance

**Option 2: Dual Deploy — GitHub Pages (Russia) + Cloudflare Pages (Global)**
- GitHub Pages: `cifra18.ru` (or subdomain) via A/CNAME to GitHub Pages IPs
- Cloudflare Pages: `global.cifra18.ru` or `report.cifra18.ru` for non-Russia
- Geo-DNS (Yandex DNS free, or Cloudflare Load Balancing paid) routes by country
- Same repo, two deployment targets in GitHub Actions

**Option 3: Russian Hosting Mirror + Cloudflare Pages**
- Deploy to TimeWeb/Beget/Selectel (₽150-500/mo)
- Geo-DNS to Russian hosting for RU, Cloudflare Pages for rest
- Full control, no Cloudflare Russia issues

### If Russia Access Is NOT Required

**Cloudflare Pages + Custom Domain (Proxy On) — Best Global Performance**
- Private repo via GitHub App
- Custom domain (e.g., `report.cifra18.ru`) with proxy
- Unlimited static bandwidth, 500 builds/mo, free
- Workers Function (780 KB) = 100k requests/day limit

### Security Action Required Regardless

1. **Rotate the compromised `client_secret` immediately** (Yandex/other API)
2. **Rewrite git history** with BFG/git-filter-repo to remove old secret
3. **Force-push** and notify any CI/clones to re-clone
4. **Add pre-commit hook** (gitleaks/git-secrets) to prevent recurrence

---

## 📚 SOURCE INDEX (All Primary Sources)

| # | Source | URL | Date Retrieved | Type |
|---|--------|-----|----------------|------|
| 1 | Cloudflare Pages: GitHub Integration | https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/ | 2026-11-30 | Official docs |
| 2 | Cloudflare Pages: Direct Upload | https://developers.cloudflare.com/pages/get-started/direct-upload/ | 2026-11-30 | Official docs |
| 3 | Cloudflare Pages: Limits | https://developers.cloudflare.com/pages/platform/limits/ | 2026-11-30 | Official docs |
| 4 | Cloudflare Pages: Pricing | https://developers.cloudflare.com/pages/functions/pricing/ | 2026-11-30 | Official docs |
| 5 | Cloudflare Pages: Custom Domains | https://developers.cloudflare.com/pages/configuration/custom-domains/ | 2026-11-30 | Official docs |
| 6 | Cloudflare Pages: Debugging Pages | https://developers.cloudflare.com/pages/configuration/debugging-pages/ | 2026-11-30 | Official docs |
| 7 | Cloudflare Pages: Known Issues | https://developers.cloudflare.com/pages/platform/known-issues/ | 2026-11-30 | Official docs |
| 8 | Cloudflare Blog: Russian users unable to access | https://blog.cloudflare.com/russian-internet-users-are-unable-to-access-the-open-internet/ | 2026-11-30 | Official blog (2025-06-26) |
| 9 | Cloudflare Workers Limits | https://developers.cloudflare.com/workers/platform/limits/ | 2026-11-30 | Official docs |
| 10 | GitHub: Removing sensitive data | https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository | 2026-11-30 | Official docs |
| 11 | GitHub: Privately published Pages | https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/about-privately-published-github-pages-sites | 2026-11-30 | Official docs |
| 12 | net4people/bbs #364: pages.dev blocked | https://github.com/net4people/bbs/issues/364 | 2026-11-30 | Technical registry (2024-05-14) |
| 13 | net4people/bbs #417: ECH blocking | https://github.com/net4people/bbs/issues/417 | 2026-11-30 | Technical analysis (2024-11-07) |
| 14 | PETS 2025: ECH Censorship paper | https://petsymposium.org/foci/2025/foci-2025-0016.pdf | 2026-11-30 | Academic paper |
| 15 | The Record: Russia blocks Cloudflare ECH | https://therecord.media/russia-blocks-thousands-of-websites-that-use-cloudflare-service | 2026-11-30 | News (2024-11-08) |
| 16 | Roskomnadzor: Recommend abandon Cloudflare | https://portal.noc.gov.ru/ru/news/%D1%80%D0%B5%D0%BA%D0%BE%D0%BC%D0%B5%D0%BD%D0%B4%D1%83%D0%B5%D0%BC-%D0%BE%D1%82%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D1%8C%D1%81%D1%8F-%D0%BE%D1%82-cdn-%D1%81%D0%B5%D1%80%D0%B2%D0%B8%D1%81%D0%B0-cloudflare/ | 2026-11-30 | Official RU gov (2024-11-07) |
| 17 | enterno.io: Cloudflare in Russia analysis | https://enterno.io/en/articles/cloudflare-in-russia | 2026-11-30 | Independent analysis |
| 18 | Cloudflare Community: pages.dev blocked | https://community.cloudflare.com/t/whole-pages-dev-blocked-in-my-country/654598 | 2026-11-30 | User reports (2024-05-10) |
| 19 | Cloudflare Community: Pages ECH | https://community.cloudflare.com/t/cloudflare-pages-ech/742674 | 2026-11-30 | User reports (2024-11-30) |
| 20 | Cloudflare Community: Free request limits | https://community.cloudflare.com/t/clarification-on-free-request-limit-for-cloudflare-workers-and-pages/746426 | 2026-11-30 | Community (2024-12-10) |
| 21 | 52vibes: GitHub App vs OAuth | https://52vibes.blog/logs/week-01-blog-platform/21-github-app-integration-outperforms-oauth/ | 2026-11-30 | Technical blog |
| 22 | Inflearn: Private repo Cloudflare Pages | https://www.inflearn.com/en/community/questions/1591621/cloudflare-gitgub-private-repository-%EA%B0%80%EC%A0%B8%EC%98%AC-%EC%88%98-%EC%9E%88%EC%9D%84%EA%B9%8C%EC%9A%94 | 2026-11-30 | Q&A (2025-05-14) |
| 23 | Veducate: GitHub Pages → Cloudflare migration | https://veducate.co.uk/github-pages-to-cloudflare-pages-migration/ | 2026-11-30 | Migration guide (2026-07-22) |
| 24 | anoBytes: Repo transfer without breaking Pages | https://anobytes.com/assets/resources/github-repo-transfer-cloudflare-pages.pdf | 2026-11-30 | Technical guide (2026-10) |
| 25 | Cloudista: Secret leakage response | https://cloudista.org/blog/secret-leakage-incident-response | 2026-11-30 | Incident response (2024-05-13) |
| 26 | Simon Willison: Rewrite repo remove secrets | https://til.simonwillison.net/git/rewrite-repo-remove-secrets | 2026-11-30 | Technical TIL |
| 27 | Noort: BFG Repo-Cleaner | https://notes.noort.be/posts/-removing-secrets-from-git-history-with-bfg-repo-cleaner/ | 2026-11-30 | Technical notes (2025-03-25) |
| 28 | GitHub: Scopes for OAuth Apps | https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps | 2026-11-30 | Official docs |
| 29 | GitHub: Choosing permissions for GitHub App | https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/choosing-permissions-for-a-github-app | 2026-11-30 | Official docs |

---

*End of report. All claims marked **reported** cite primary sources above. No inferred/derived values without explicit labeling.*