---
title: What's new in web security in 2026
desc: What's new in web security to review your project: OWASP Top 10:2025, a critical React flaw, scripts blocked in npm 12 and changes in MCP.
pkgs: npm, next, react, dompurify, @modelcontextprotocol/server
---
Reviewed in December 2026. If you do one thing, make it this: **check that your Node 26, React and Next.js are patched**. The rest can wait until tomorrow.

## Do this today
```bash
node -v      # if it is 26.x, it must be 26.15.1 or later
npm ls react-server-dom-webpack react-server-dom-turbopack next react-router
npm audit
```
**CVE-2025-55182** has the maximum severity (10 out of 10): code execution on the server without logging in, in apps with React Server Components. It affects the `react-server-dom-*` packages 19.0, 19.1.0, 19.1.1 and 19.2.0, and the frameworks that include them (Next.js, React Router, Waku...). The app is vulnerable even if you never wrote a Server Function. More flaws followed, for denial of service and source code exposure, the last one in January 2026: do not stop at the first patch, go to the latest version of your line.

If your React does not use a server, this flaw does not affect you.

**Next.js** released another batch of high-severity patches on 15 December 2026: install **16.5.2 or 15.5.31, or later**. The same announcement says that bypassing `proxy.ts` (formerly `middleware.ts`) **no longer counts as a vulnerability**: it is not a security boundary. Check permissions in the page, the action or the data layer.

**Node.js 26 before 26.15.1** has a critical flaw in `JSON.parse` (CVE-2026-143945, published on 17 December 2026): anyone who can send JSON to your server can crash it or run code. A `try/catch` **does not protect you**. Node 24 and 22 are not affected. Also check the version on your hosting, in your Docker images and in CI. [Official notice](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability).

## OWASP Top 10:2025
| Rank | Risk | What changes for you |
|---|---|---|
| A01 | Broken access control | Still first: check ownership of every resource |
| A02 | Security misconfiguration | Moves up: open database rules, debug left on |
| A03 | **Software supply chain failures** | Widens "outdated components" to packages, CI and accounts |
| A04 | Cryptographic failures | |
| A05 | Injection | Lower rank, not lower importance |
| A06 | Insecure design | |
| A07 | Authentication failures | |
| A08 | Integrity failures | |
| A09 | Logging and alerting failures | |
| A10 | **Mishandling of exceptional conditions** | New: errors that leak data or let people through ("fail open") |

A10 is a favourite of AI-generated code:
```ts
// bad: if the check fails, it lets them through
try { await checkPermission(user, doc); } catch (e) { console.error(e); }
return doc;
// good: when in doubt, no
if (!(await canView(user, doc).catch(() => false))) return res.status(403).end();
```

## npm 12: scripts, blocked
`postinstall` is the usual way in for malicious code. Since npm 12 (8 July 2026) those scripts do not run without permission:
```bash
npm install -g npm@12
npm install-scripts ls                # pending review
npm install-scripts approve sharp     # approves that specific version
npm install-scripts deny odd-package
```
The list lives in `allowScripts` in your `package.json`: commit it and review it like code. Avoid `approve --all`, which cancels the protection.

## Browser
| Defence | Status |
|---|---|
| **Trusted Types**: blocks `innerHTML` with untreated strings | In the major browsers since February 2026; React 19.3 supports it |
| Native **Sanitizer API** | Chrome 159, Edge 159 and Firefox 158; Safari is missing. Keep DOMPurify |

Try Trusted Types without breaking anything, in report mode:
```text
Content-Security-Policy-Report-Only: require-trusted-types-for 'script'
```

## If you use MCP
The **2026-07-28** specification tightens authorization: the client must validate the issuer (`iss`) and may not reuse credentials with a different authorization server. It also removes protocol sessions: if your server relied on `Mcp-Session-Id` to know who is calling, change that. More in [what's new in AI](@/ia/novedades).

> [!AI] With AI
> "Find the `catch` blocks in this code that carry on after a permission or payment check fails." A five-minute review that finds A10 flaws.

Source: [React advisory](https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components), [Next.js patches](https://nextjs.org/blog/december-2026-security-release), [OWASP Top 10:2025](https://owasp.org/Top10/2025/), [npm scripts](https://docs.npmjs.com/cli/commands/npm-install-scripts) and [MCP changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

=== esquema
# Urgent
- Node 26 — move to 26.15.1 or later.
- CVE-2025-55182 — upgrade React and your framework if you use a server.
# OWASP 2025
- A03 — supply chain: packages, CI and accounts.
- A10 — errors that leak data or let people through.
# New defences
- npm 12 — approve scripts one by one.
- Trusted Types — cuts off XSS through innerHTML.
=== test
? Who does CVE-2025-55182 affect?
- Any page with React
* Apps with unpatched React Server Components
- Only those who wrote Server Functions
! It is enough for the app to support Server Components.
? Which category is new in OWASP Top 10:2025?
* Mishandling of exceptional conditions
- Injection
- Broken access control
! It includes failures that let people through.
? Why avoid npm install-scripts approve --all?
- Because it deletes the lockfile
- Because it is slower
* Because it approves unreviewed exactly what you wanted to filter
! Approve only the packages that need it.
? Can you replace DOMPurify with the Sanitizer API on a public site?
* Not yet: Safari is missing
- Yes, it is everywhere
- Only in dark mode
! Check again once it is Baseline.
