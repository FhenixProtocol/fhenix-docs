# Fhenix App docs

Pages under `app/` document the Fhenix App, served at `/app/...`. The root `AGENTS.md` and `STYLE.md` apply here too.

The Fhenix App (app.fhenix.io) is the wallet for confidential tokens, and confidential trading lives inside it. It replaced the Genesis app, the Wallet Module, and the separate Trading product. Old `/wallet/...` and `/trading/...` URLs redirect here (`/trading/:slug*` to `/app/trading/:slug*`): keep those redirects in `docs.json`. The app links to `/wallet/settings-and-permits/index` for permits, so that redirect must keep working.

The landing page keeps a separate "Trading" card, marked "Live", that links to `/app/trading`.

The guide has one page per app page, in menu order: Overview and Get started, then Dashboard, Shield, Unshield and claim, Send, Trading, Permits, and Apps, then Troubleshooting and FAQ. It has no screenshots yet: they come from the design pass.

## Trading

Trading docs live in `app/trading/`, served at `/app/trading/...`, but they are their own "Trading" product in `docs.json`, not a group of the Fhenix App product. The Fhenix App side has one page, `app/trade.mdx` ("Trading"), that says where trading opens in the app and links to the trading guide. It can't be `app/trading.mdx`: that path would clash with `app/trading/index.mdx`.

The trading guide has one page per screen or dialog, with a numbered "What the screen shows" (or "What the dialog shows") list above the steps. Pages are grouped as Get started, Trade (Finding and filling orders, Posting and managing orders), Smart contracts (Source code, Audit, Contract addresses), and Help (Troubleshooting, Help in the app, FAQ). It has no screenshots: the old Trading Module screenshots showed the UI before the redesign and were removed. New ones come from the design pass and go in `app/trading/images/`.

Yonatan and Alex review Fhenix App changes.

## Facts

- The source of truth is the platform app in the TGE platform repo (`apps/platform`, variant `platform`) and the live app. Read the `main` branch, not a feature branch: features behind `comingSoon` in `packages/core/src/app-config.ts` are not live.
- Networks: Arbitrum One (default) and Ethereum mainnet, from `VITE_ENABLED_NETWORKS` on Production. Supported tokens come from `contracts/tokenlist/deployments/tokenlist.json`.
- `app/apps.mdx` mirrors the Apps page: names, categories, descriptions, links, and Live or Soon status come from `apps/platform/src/shell/apps-list.ts`, except Confidential Trading: that is the Fhenix App's own trading, documented in `app/trading/`, so it is left off this page. Update the page when that list changes.
- Trading is the `otc` app (`apps/otc`), mounted at `/trade`. The guide is written against the trading redesign (branch `feat/trading-redesign`), where `otc` is out of `comingSoon`. Merge trading changes only once that is on `main` and live, and keep the "Live" wording in `app/index.mdx`, `app/dashboard.mdx`, `app/trade.mdx`, and the landing card in step with it.
- The contract source is public: [FhenixProtocol/confidential-trading](https://github.com/FhenixProtocol/confidential-trading) (`contracts/OTC/ConfidentialOTC.sol`, design reference in `docs/OTC_REFERENCE.md`). Link it from trading pages; the TGE platform copy in `contracts/otc/` has the same logic. Audit reports are PDFs in `app/trading/contracts/audits/`, copied from the repo's `audit/` folder, and listed on `app/trading/contracts/audit.mdx`.
- Size tiers: the contract emits one tier for every order of $100K or more, which the app labels XL (`$100K - $1M`). The app's XXL tier above $1M is not emitted. Document what the app shows, not the planned tier (`apps/otc/src/lib/brackets.ts`).
- The in-app FAQ (`apps/otc/src/components/market/OtcInfoModal.tsx`) has stale lines (XXL, "Reveal for", the "Live" price label). `app/trading/faq.mdx` follows the UI, not that text.
- Never write a technical claim you have not verified against the current source of the relevant repo or the published packages. Docs drift is the failure mode this project exists to fix.
- Current behavior and future plans never mix. Label future work as such, on its own page.
- No internal names: hostnames, cloud project names, environment names, deployment bundle names, feature flags.
- Never link to a private repository; readers get a 404. The TGE platform repo is private.
