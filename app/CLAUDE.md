# Fhenix App docs

Pages under `app/` document the Fhenix App, served at `/app/...`. The root `AGENTS.md` and `STYLE.md` apply here too.

The Fhenix App (app.fhenix.io) is the wallet for confidential tokens, and confidential trading lives inside it. It replaced the Genesis app, the Wallet Module, and the separate Trading product. Old `/wallet/...` and `/trading` URLs redirect here: keep those redirects in `docs.json`. The app links to `/wallet/settings-and-permits/index` for permits, so that redirect must keep working.

The landing page keeps a separate "Trading" card, marked "Coming soon", that links to `/app/trading`. Update its badge and link text when trading launches.

The guide has one page per app page, in menu order: Overview and Get started, then Dashboard, Shield, Unshield and claim, Send, Permits, and Apps, then Troubleshooting and FAQ. It has no screenshots yet: they come from the design pass.

Trading has its own docs in `app/trading/`, served at `/app/trading/...`, with its own "Trading" group in the navigation. Today it holds only `index.mdx`, a coming-soon page. Add trading pages to that folder and to the group.

Yonatan and Alex review Fhenix App changes.

## Facts

- The source of truth is the platform app in the TGE platform repo (`apps/platform`, variant `platform`) and the live app. Read the `main` branch, not a feature branch: features behind `comingSoon` in `packages/core/src/app-config.ts` are not live.
- Networks: Arbitrum One (default) and Ethereum mainnet, from `VITE_ENABLED_NETWORKS` on Production. Supported tokens come from `contracts/tokenlist/deployments/tokenlist.json`.
- `app/apps.mdx` mirrors the Apps page: names, categories, descriptions, links, and Live or Soon status come from `apps/platform/src/shell/apps-list.ts`, except Confidential Trading: that is the Fhenix App's own trading, documented in `app/trading/`, so it is left off this page. Update the page when that list changes.
- Trading (the `otc` module) is "Soon" until it leaves `comingSoon`. Until then `app/trading/index.mdx` stays a coming-soon page. Write the trading guide only against what is live.
- Never write a technical claim you have not verified against the current source of the relevant repo or the published packages. Docs drift is the failure mode this project exists to fix.
- Current behavior and future plans never mix. Label future work as such, on its own page.
- No internal names: hostnames, cloud project names, environment names, deployment bundle names, feature flags.
- Never link to a private repository; readers get a 404. The TGE platform repo is private.
