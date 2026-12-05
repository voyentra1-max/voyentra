# Low-Cost Launch Path

**Status:** Prepared for a static public preview
**Owner:** Project Owner / Principal Technology Architect
**Reviewed:** 6 December 2026

## Current product boundary

The current repository contains a static marketing page and a health endpoint. It does not yet provide trip search, accounts, supplier offers, bookings, payments, or customer data storage. The launch path below publishes the existing brochure page only. Do not present it as a working booking platform or collect customer information through it.

## Lowest-cost hosting path

Use Cloudflare Pages Free for the current static Next.js export. As checked on 6 December 2026, static asset requests are free and unlimited; the Free plan allows 500 builds per month, one concurrent build, and up to 20,000 files per site. A custom domain is optional; the `pages.dev` project address can be used until a domain is available.

The repository supports a separate static-export build by setting `VOYENTRA_STATIC_EXPORT=true`. It emits `apps/web/out`, which Cloudflare Pages can serve as static files. The normal local/CI Next.js build keeps its existing server-oriented settings. This avoids committing to a paid application server while the site remains informational.

### Cloudflare Pages project settings

- Framework preset: **Next.js (Static HTML Export)**
- Production branch: `main`
- Root directory: `/`
- Build command: `VOYENTRA_ENV=production VOYENTRA_DEBUG=false VOYENTRA_STATIC_EXPORT=true pnpm --filter web run build`
- Build output directory: `apps/web/out`
- Install command: `pnpm install --frozen-lockfile`

Enable GitHub integration for the repository to get preview deployments for pull requests and automatic production builds from `main`. Keep all backend, database, payment, and supplier credentials out of this static project; it does not need any secrets.

## Scope before public announcement

The generated page is only a placeholder for the future service. Before announcing it as a business launch, the owner must approve the public copy, service area, contact method, business identity, and any applicable privacy/legal text. Until a real customer workflow exists, do not add a booking or payment promise, sign-up form, or customer-data collection.

## Avoided costs and excluded deployment options

- Do not provision a VPS, database, payment account, AI provider, or paid hosting plan for the present static page.
- Do not use GitHub Pages for the commercial business site; GitHub documents that Pages is not intended or allowed as free hosting for an online business.
- Do not use Vercel Hobby for the business site; its terms restrict that plan to personal or non-commercial use.
- Reassess paid or managed compute only when the approved product needs a server-side API, persistent customer data, bookings, or supplier integrations.

## Deployment boundary

The static build is prepared in the repository, but the public site is not deployed. Cloudflare account access and repository integration are required to create the Pages project. Any later paid service must be reviewed against a stated monthly budget before activation.

## Provider documentation

- [Cloudflare Pages limits and Free plan](https://developers.cloudflare.com/pages/platform/limits/)
- [Cloudflare Pages static asset pricing](https://developers.cloudflare.com/pages/functions/pricing/)
- [Cloudflare guide for static Next.js sites](https://developers.cloudflare.com/pages/framework-guides/nextjs/deploy-a-static-nextjs-site/)
- [Next.js static export requirements](https://nextjs.org/docs/app/guides/static-exports)
- [GitHub Pages usage limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- [Vercel terms of service](https://vercel.com/legal/terms)
