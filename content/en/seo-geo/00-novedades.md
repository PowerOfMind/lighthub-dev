---
title: What's new in SEO and AI search
desc: What's new in SEO in 2026 according to Google: the end of FAQ rich results, an official AI Overviews guide, llms.txt, new reports and Web Vitals.
pkgs: web-vitals
---
Reviewed in December 2026. The news of the year is that **Google published its own guide to appearing in AI Overviews and AI Mode**, and it dismantles much of what is sold as GEO.

## What Google says you can ignore
| Common advice | What the official guide says |
|---|---|
| Create an `llms.txt` | Google Search **ignores it**: it neither helps nor hurts. Keep it if other tools use it |
| Chunk your content for AI | Not needed, and there is no ideal length |
| Rewrite your text for the models | Not needed: they understand synonyms |
| Chase artificial mentions on other sites | Of little use, and spam filters also apply to AI answers |
| Special schema.org markup for AI | There is none. Structured data still matters for rich results |
| One page per search variant | It may breach the scaled content abuse policy |

This applies to **Google**. ChatGPT, Perplexity and others have not published an equivalent, so there is still more uncertainty there.

## What it does ask for
1. **Content that is not generic.** First-hand experience, your own data, a point of view. A summary of what is already everywhere gives no reason to cite you.
2. **An indexed page with snippets allowed.** Without that you cannot appear in AI answers.
3. **The site included in the AI features** in Search Console: check it.
4. **Correct, up-to-date facts.**

## Changes that may affect you
| Date | Change | What to do |
|---|---|---|
| May 2026 | **FAQ rich results disappear** | Do not add `FAQPage` hoping to see them. Removing existing markup is not urgent |
| April 2026 | New policy against **back button hijacking** | Review ad scripts and uses of `history.pushState` on load |
| July 2026 | Google sends users to your AMP page, not its cache | A good time to ask whether you still need AMP |
| June 2026 | Domain change: notify for each variant | Use the tool for both `www` and non-`www` |
| December 2026 | "Preferred sources" is now called **favorites** | If you have the button, it keeps working |

## Measuring AI visibility
Search Console now gives **clicks and CTR for AI features**, query groups and impression share (how often the answer links to your site). You used to have to ask each assistant by hand; for Google, not any more. For the rest, [the manual method](@/seo-geo/geo) still applies.

## Core Web Vitals
- Thresholds have not changed: LCP 2.5 s, INP 200 ms, CLS 0.1.
- The APIs that measure **LCP and INP are in all major browsers** since December 2025. Your own measurements can now include Safari; compare by browser before worrying about a jump.
- **`web-vitals` 6** measures **soft navigations** (route changes in an SPA) in Chromium 151 or later. Until now an SPA only measured the first load.
```js
import {onLCP, onINP, onCLS} from 'web-vitals';

const send = m => navigator.sendBeacon('/metrics', JSON.stringify({n: m.name, v: m.value, id: m.id}));
onLCP(send); onINP(send); onCLS(send);
```
- **Transitions between pages without JavaScript**, in the major browsers since December 2026. A static site can feel like an app:
```css
@view-transition { navigation: auto; }
```

## What to do this week
1. Open the AI report in Search Console and note your five pages with the most impressions.
2. To each one add something only you can tell: a measurement, a mistake you made, a screenshot.
3. Delete or merge pages that say the same as everyone else's.

> [!AI] With AI
> Ask: "What is on this page that is not already in the official documentation or the top ten results?" If the answer is "nothing", that is your SEO problem, not the tags.

Source: [Google's guide to AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Search documentation updates](https://developers.google.com/search/updates), [web-vitals 6](https://github.com/GoogleChrome/web-vitals/blob/main/docs/upgrading-to-v6.md) and [Baseline](https://web.dev/baseline).

=== esquema
# AI search
- Google's official guide — it is SEO, with no separate tricks.
- llms.txt — Google ignores it.
- Non-generic content — what weighs most in the long run.
# Changes
- FAQ rich results — removed in May 2026.
- Back button — tampering with it is spam.
# Measuring
- Search Console — clicks and CTR in AI features.
- web-vitals 6 — soft navigations in Chromium.
=== test
? What effect does llms.txt have on Google Search?
- It improves citations in AI Overviews
* None: it is ignored
- It penalises the site
! Their guide says so; it may help you with other tools.
? Is it worth adding FAQPage to get rich results on Google?
* No, they stopped showing in May 2026
- Yes, it is the fastest way
- Only on mobile
! Google also removed its documentation.
? Where do you see clicks coming from Google's AI features?
- In robots.txt
- In Lighthouse
* In Search Console
! There are specific reports with clicks, CTR and impression share.
? An SPA only recorded LCP on the first load. What improves that?
* web-vitals 6, with soft navigations in Chromium 151
- Raising the threshold to 4 seconds
- Removing the router
! Other browsers still measure only the initial load.
