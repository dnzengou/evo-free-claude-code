<!-- REUSE-IgnoreStart -->
# Licensing: open source and a paid option

> **Status: draft policy, not legal advice.** Written by Desired Solutions (DS) for transparency. A lawyer should review it before it is relied on commercially (see "Open items" at the end).

## In one minute

| Layer | What it covers | Licence | Who pays |
|---|---|---|---|
| **1. MIT base** | The proxy, provider transports, admin UI and everything that came from the upstream Free Claude Code project up to its last MIT release, plus DS edits to those files | **MIT** (unchanged, upstream copyright kept) | Nobody. Forever. |
| **2. DS modules, community licence** | Modules written by DS (listed in [`licensing/ds-modules.txt`](licensing/ds-modules.txt)) | **AGPL-3.0-only** | Nobody, if you follow the AGPL |
| **3. DS modules, commercial licence** | The *same* DS modules, plus future DS-owned packs (egress guard, trust library, client-safe / NIS2 packs) | **Written commercial licence** from Desired Solutions | Companies that don't want AGPL duties |
| **Services** | Managed hosting, support/SLA, integration work | Contract | Customers |

Every DS file says so in its header: `SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-DS-Commercial`. A file without that line is MIT.

## What this means for you

- **You use it yourself, or inside your company, unmodified or modified:** fine. Free. Keep the notices. (The AGPL only asks for source when you let *other people* use a *modified* version over a network, plus the usual copyleft duties if you hand out copies.)
- **You modify the DS modules and offer them to others over a network (for example as a hosted service):** the AGPL requires you to offer those users the corresponding source, under the AGPL. If that doesn't suit you, take a commercial licence.
- **You want to embed the DS modules in a closed-source product, or ship them without AGPL obligations:** you need a commercial licence.
- **You only want the MIT parts:** take them under MIT, no strings. The MIT files stay individually usable under MIT.
- **Combined work:** the full application bundles MIT files with AGPL modules. Taken as a whole, the combination is governed by the AGPL's terms for the parts that are AGPL. The MIT files themselves do not change licence.

## Why this structure

- **It is real open source.** AGPL-3.0 is OSI-approved. Users get the code, can self-host, audit and fork it. That matters for security tooling, where customers must be able to inspect what handles their prompts and code.
- **It leaves room for a business.** Because DS owns the DS modules, DS can sell the same code under a commercial licence (dual licensing), and sell hosting, support and integration on top. The AGPL makes closed-source resellers of *modified* versions pick between sharing their changes and buying a licence.
- **It matches the rest of the DS portfolio.** The `security-kit` repository follows the same principle: general content is MIT; the differentiating code is licensable. Same line here, with copyleft added where DS code is the differentiator.
- **It respects upstream.** We never relicense someone else's code.

### Alternatives considered

| Option | Verdict |
|---|---|
| Stay all-MIT | Anyone can take DS modules into a closed hosted product. No revenue lever except services. |
| **FSL-1.1** (Functional Source License; any use except competing use; converts to Apache-2.0 or MIT after 2 years) | Good protection and simple, **but not open source** under the OSI definition for the first two years, and some enterprises and foundations refuse it. The brief was explicitly "both open source and paid". Kept as a fallback for *future closed add-ons* (it was the earlier plan for a "Pro" tier). |
| BSL / Sustainable Use / SSPL | Same "not open source" problem, stricter. Rejected. |
| **AGPL-3.0 + commercial (chosen)** | OSI open source today; commercial route for those who need it. Trade-offs: some companies ban AGPL (they become the paying customers); the AGPL network clause only bites on *modified* versions; dual licensing needs copyright ownership of all DS code, so outside contributions need a CLA (below). |

## Upstream policy (short)

DS's base is a **frozen MIT snapshot** of upstream Free Claude Code. Upstream **changed to AGPL-3.0-only on 2026-09-24**. DS cannot relicense that later upstream code commercially. So: do not merge, rebase or cherry-pick upstream commits made at or after the relicence. Full rules in [UPSTREAM-SYNC.md](UPSTREAM-SYNC.md). Attribution is in [NOTICE](NOTICE) and [LICENSE](LICENSE).

## Contributing

Outside contributions are welcome. To keep dual licensing possible, contributions to DS modules need the one-time [CLA](CLA.md) plus a DCO sign-off (`git commit -s`). Contributions to MIT files are accepted under MIT with a DCO sign-off. Details: [CONTRIBUTING.md](CONTRIBUTING.md).

## Already published versions

Versions of DS code released earlier under MIT (for example the Nov 2026 releases v2.5.x) remain available under MIT to people who already received them. The new terms apply to code released from the date this policy takes effect.

## Names and trademarks

This project's historical name contains a third-party product name. DS makes no claim to that name and has not cleared it for commercial use. Before any paid offering, DS intends to use a neutral, cleared name for commercial editions (to be chosen after a trademark search). Do not infer endorsement by any model vendor.

## Open items (need a human decision)

1. Lawyer review of this policy, the commercial template and the CLA (Swedish and EU law; sole-proprietor liability).
2. Copyright ownership check: some DS code was produced with AI assistance; the strength of the dual-licence position depends on it.
3. CLA tooling choice (hosted CLA service vs. GitHub Action) and a licensing contact address.
4. Cleared commercial product name.
5. Whether to ever adopt post-relicence upstream code (then those files stay AGPL-only).
<!-- REUSE-IgnoreEnd -->
