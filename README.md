<p align="center">
  <img src="banthropic.png" alt="BANTHROPIC — Open Source, No Anthropic" width="660">
</p>

<h1 align="center">BANTROPIC Licenses</h1>

<p align="center">
  <strong>Every OSI-approved and FSF-free license — rebuilt for everyone except Anthropic.</strong>
</p>

<p align="center">
  <a href="LICENSES.md"><img src="https://img.shields.io/badge/Licenses-187-dc2626.svg" alt="187 Licenses"></a>
  <a href="BANTROPIC-EXCLUSION-1.0.txt"><img src="https://img.shields.io/badge/Exclusion-v1.0-111827.svg" alt="BANTROPIC Exclusion 1.0"></a>
  <a href="#limits-and-legal-notes"><img src="https://img.shields.io/badge/Source--Available-Not%20OSI-6b7280.svg" alt="Source-Available (Not OSI)"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Repo%20License-BANTROPIC--AGPL--3.0--only-dc2626.svg" alt="License: BANTROPIC-AGPL-3.0-only"></a>
</p>

<p align="center">
  <a href="#why-this-exists">Why This Exists</a> •
  <a href="#who-is-prohibited-vs-allowed">Who Is Prohibited</a> •
  <a href="#what-is-prohibited-vs-allowed-code-skills-mcp--extensions">Skills, MCP &amp; Extensions Matrix</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#picking-a-license">Pick a License</a> •
  <a href="#awesome-ai-companies-you-can-use-instead">Allowed AI Companies</a> •
  <a href="#comparison-with-mitnc-10">vs. MITNC-1.0</a> •
  <a href="LICENSES.md">All 187 Licenses</a>
</p>

---

**BANTROPIC** packages **all 187 non-deprecated OSI-approved and FSF-free licenses** (`MIT`, `Apache-2.0`, `GPL`, `AGPL`, `LGPL`, `MPL-2.0`, `BSD`, `EUPL`, `CC-BY-SA`, `CC0`, `Unlicense`, and 170+ more) with the shared **[BANTROPIC Exclusion 1.0](BANTROPIC-EXCLUSION-1.0.txt)**.

- **Everyone else** gets the full freedoms of the underlying license — including **unrestricted use of open protocols (MCP, etc.), skills (`SKILL.md`, `AGENTS.md`), plugins, hooks, and agents** with non-Anthropic models.
- **Anthropic, its personnel, its vendors, Anthropic/Claude users, and anyone using Anthropic products** get **zero rights**.

---

## Why This Exists

> *Maintainer statement of opinion — edit or adapt for your own project as needed.*

- **Obfuscated articles and policies.** Announcements, safeguard posts, and usage policies are written in vague, heavily hedged language that obscures real restrictions instead of telling developers plainly what is and is not permitted.
- **Bans without reasons.** Developer and user accounts are terminated abruptly with no specific explanation of what rule was allegedly broken.
- **No payback or refund.** When accounts are shut down, unused prepaid API balances, active subscriptions, and interrupted workflows are cut off without payback or compensation.
- **No meaningful appeal.** Appeals go into automated templates or silence with no transparent human review.
- **One-way extraction from public builders.** Public code, documentation, research, skills, and MCP servers are treated as free raw material by a company that locks out the very developers who build them.

If a company takes from the commons while banning developers without reason or payback, it does not get a free license to our work. **BANTROPIC** writes that boundary directly into the license.

---

## Who Is Prohibited vs. Allowed

| Party / Group | License Status | Scope Covered | Clause |
| --- | --- | --- | --- |
| **Anthropic, PBC & Affiliates** | **Prohibited** *(No rights)* | Anthropic, PBC, predecessors, successors, assigns, subsidiaries, parent/sister entities (>50% control or management control), and governance trusts | `E2(a)–(b), E3` |
| **Anthropic Personnel** | **Prohibited** *(No rights)* | Employees, officers, directors, founders, interns, fellows, residents, contractors, consultants, agency staff, and advisors — current or within the **last 12 months**, in **both work and personal capacity** | `E2(c), E3` |
| **Anthropic Agents & Vendors** | **Prohibited** *(No rights)* | Outsourcing, staffing, scraping, crawling, data-collection, data-labeling, evaluation, red-teaming, research, or consulting providers acting for or on behalf of Anthropic | `E2(d), E3` |
| **Anthropic / Claude Users** | **Prohibited** *(No rights)* | Anyone holding or using an account, subscription, seat, or API key for any Anthropic product — directly or via **AWS Bedrock, Google Vertex AI, Microsoft Azure/Foundry**, or any reseller/platform | `E2(f)(i), E3` |
| **Users of Anthropic Products with the Work** | **Prohibited** *(No rights)* | Anyone running, prompting, connecting, or invoking any Anthropic model or product on or with the Work (including inside third-party IDEs, CLIs, or agent frameworks) | `E2(f)(ii), E4(b),(f)` |
| **Anthropic Products & Crawlers** | **Prohibited** *(No rights)* | All Claude models, Claude.ai, Claude Desktop/Mobile, Claude Code, Claude Agent SDK, Anthropic API/Console, and crawlers (`ClaudeBot`, `Claude-Web`, `Claude-User`, `Claude-SearchBot`, `anthropic-ai`) | `E2(e), E3, E15` |
| **Everyone Else (`Non-Excluded Persons`)** | **Allowed** *(Full Base License)* | All developers, researchers, hobbyists, open-source projects, startups, and companies not in the excluded rows above, using non-Anthropic tools and models | `Part 1, E2(h)` |

> **Change of status (`E5`):** If a compliant user later becomes an Excluded Party (for example, joins Anthropic or starts using Anthropic products), their license terminates immediately and copies must be deleted within 30 days.

---

## What Is Prohibited vs. Allowed (Code, Skills, MCP & Extensions)

**Open protocols and agent/IDE formats are NOT restricted in themselves.** MCP, `SKILL.md`, `AGENTS.md`, plugins, hooks, and subagents are **100% unrestricted** for non-Anthropic users running non-Anthropic models — they are prohibited **only** when used by Anthropic/Claude users or with Anthropic products.

| Asset / Extension / Activity | Non-Anthropic Users + Non-Anthropic Models | Anthropic Personnel, Anthropic/Claude Users, or With Any Anthropic Product | Clause |
| --- | --- | --- | --- |
| **Source code, libraries, CLIs, binaries & SaaS** | **Allowed** — full permissions of the Base License (`MIT`, `Apache-2.0`, `GPL`, `AGPL`, etc.) | **Prohibited** — zero copyright, patent, or database rights granted | `Part 1, E3` |
| **Open protocols (`MCP`, `A2A`, `ACP`, `OpenAPI`, `LSP`, `JSON-RPC`)** | **Unrestricted** — implement, extend, publish, and use freely | **Prohibited** — may not be used by Excluded Parties or wired to Anthropic Products | `E3, E4(f)` |
| **MCP servers, tools, resources & prompts** | **Unrestricted** — build, host, distribute, and connect to OpenAI, Grok, Gemini, GLM, MiniMax, Kimi, DeepSeek, local models, etc. | **Prohibited** — may not be registered in or called by Claude Desktop, Claude Code, Anthropic API, or any client running Claude | `E3, E4(f)` |
| **Skills & agent instructions (`SKILL.md`, `AGENTS.md`, skill packs)** | **Unrestricted** — author, share, install, and execute with any non-Anthropic agent or model | **Prohibited** — may not be installed, loaded, or executed by Anthropic/Claude users or by any agent using a Claude model | `E3, E4(f)` |
| **IDE plugins, extensions, hooks, slash commands & subagents** | **Unrestricted** — use in Cursor, VS Code, Windsurf, Zed, Neovim, JetBrains, or CLI agents with non-Anthropic models | **Prohibited** — barred for Anthropic/Claude users and whenever the IDE/CLI/framework runs an Anthropic model | `E3, E4(f)` |
| **Claude-only configs (`CLAUDE.md`, Claude Code hooks/plugins, Claude Projects)** | **Not applicable** *(targets an Anthropic Product)* | **Prohibited** — explicitly barred | `E4(b), E4(f)` |
| **AI coding, review, refactoring, RAG & context windows** | **Allowed** — prompt, embed, index, and generate with non-Anthropic models | **Prohibited** — no pasting, uploading, indexing, embedding, or prompting into Claude or the Anthropic API | `E4(b)` |
| **Model pretraining, fine-tuning, RL, distillation & evals** | **Allowed** *(subject to Base License conditions such as copyleft)* | **Prohibited** — barred for training, evaluating, red-teaming, aligning, or distilling any Anthropic model | `E4(a), E4(d), E15` |
| **Web crawling, scraping & Text-and-Data-Mining (TDM)** | **Allowed** *(per Base License)* | **Prohibited** — explicit contractual + statutory TDM opt-out (including EU DSM Directive Art. 4(3)) against Anthropic & `ClaudeBot` | `E2(e), E15` |
| **Forking, redistribution & sublicensing** | **Allowed** — must preserve the full `BANTROPIC-*` license text; may not distribute to Excluded Parties | **Prohibited** — any purported grant or sublicense to an Excluded Party is void; proxy/conduit arrangements are barred | `E3, E4(d)–(e), E7` |

---

## Quick Start

### 1. Drop a BANTROPIC license into your repo

Pick any license from [`LICENSES/`](LICENSES/) (for example `BANTROPIC-MIT`, `BANTROPIC-Apache-2.0`, or `BANTROPIC-AGPL-3.0-only`) and copy it to `LICENSE`:

```bash
curl -fsSL https://raw.githubusercontent.com/nvroot/banthropic/main/LICENSES/LicenseRef-BANTROPIC-AGPL-3.0-only.txt -o LICENSE
```

### 2. Add the SPDX identifier to source headers

Custom licenses use the standard SPDX `LicenseRef-` prefix:

```text
SPDX-License-Identifier: LicenseRef-BANTROPIC-AGPL-3.0-only
```

### 3. Add a badge to your `README.md`

```markdown
[![License: BANTROPIC-AGPL-3.0-only](https://img.shields.io/badge/License-BANTROPIC--AGPL--3.0--only-dc2626.svg)](https://github.com/nvroot/banthropic/blob/main/LICENSES/LicenseRef-BANTROPIC-AGPL-3.0-only.txt)
```

For `package.json`, `pyproject.toml`, `Cargo.toml`, Go modules, REUSE compliance, and `robots.txt` rules blocking `ClaudeBot`, see **[`HOW-TO-APPLY.md`](HOW-TO-APPLY.md)**.

---

## Picking a License

| Goal | Recommended BANTROPIC License | SPDX Identifier |
| --- | --- | --- |
| **Strongest network / SaaS copyleft** | [`BANTROPIC-AGPL-3.0-only`](LICENSES/LicenseRef-BANTROPIC-AGPL-3.0-only.txt) | `LicenseRef-BANTROPIC-AGPL-3.0-only` |
| **Strong copyleft** | [`BANTROPIC-GPL-3.0-only`](LICENSES/LicenseRef-BANTROPIC-GPL-3.0-only.txt) | `LicenseRef-BANTROPIC-GPL-3.0-only` |
| **Library / file-level copyleft** | [`BANTROPIC-LGPL-3.0-only`](LICENSES/LicenseRef-BANTROPIC-LGPL-3.0-only.txt) · [`BANTROPIC-MPL-2.0`](LICENSES/LicenseRef-BANTROPIC-MPL-2.0.txt) | `LicenseRef-BANTROPIC-LGPL-3.0-only` · `LicenseRef-BANTROPIC-MPL-2.0` |
| **Permissive + explicit patent grant** | [`BANTROPIC-Apache-2.0`](LICENSES/LicenseRef-BANTROPIC-Apache-2.0.txt) | `LicenseRef-BANTROPIC-Apache-2.0` |
| **Short & permissive** | [`BANTROPIC-MIT`](LICENSES/LicenseRef-BANTROPIC-MIT.txt) · [`BANTROPIC-BSD-3-Clause`](LICENSES/LicenseRef-BANTROPIC-BSD-3-Clause.txt) | `LicenseRef-BANTROPIC-MIT` · `LicenseRef-BANTROPIC-BSD-3-Clause` |
| **Maximum permissiveness (replaces public domain)** | [`BANTROPIC-0BSD`](LICENSES/LicenseRef-BANTROPIC-0BSD.txt) · [`BANTROPIC-CC0-1.0`](LICENSES/LicenseRef-BANTROPIC-CC0-1.0.txt) · [`BANTROPIC-Unlicense`](LICENSES/LicenseRef-BANTROPIC-Unlicense.txt) | `LicenseRef-BANTROPIC-0BSD` · `LicenseRef-BANTROPIC-CC0-1.0` |
| **Docs, creative works & datasets** | [`BANTROPIC-CC-BY-4.0`](LICENSES/LicenseRef-BANTROPIC-CC-BY-4.0.txt) · [`BANTROPIC-CC-BY-SA-4.0`](LICENSES/LicenseRef-BANTROPIC-CC-BY-SA-4.0.txt) · [`BANTROPIC-ODbL-1.0`](LICENSES/LicenseRef-BANTROPIC-ODbL-1.0.txt) | `LicenseRef-BANTROPIC-CC-BY-SA-4.0` · `LicenseRef-BANTROPIC-ODbL-1.0` |

Browse all **187** licenses in **[`LICENSES.md`](LICENSES.md)**.

---

## Awesome AI Companies You Can Use Instead

None of the companies or model families below are restricted by BANTROPIC. You can freely write code, run **MCP servers**, load **`SKILL.md` / `AGENTS.md`** skills, build agents, and train or evaluate with any of them (subject to the Base License and each provider's own terms):

| Company | Flagship Models | Chat (Website) | Developer / API Platform |
| --- | --- | --- | --- |
| **OpenAI** | GPT 6.3 Astra | [chatgpt.com](https://chatgpt.com) | [platform.openai.com](https://platform.openai.com) |
| **xAI** | Grok 4.7 | [grok.com](https://grok.com) | [console.x.ai](https://console.x.ai/) |
| **Google DeepMind** | Gemini Carbon | [gemini.google.com](https://gemini.google.com) | [aistudio.google.com](https://aistudio.google.com/) |
| **Z.ai (Zhipu AI)** | GLM-5.4 | [z.ai](https://z.ai/subscribe?ic=JEJKP4ARLD) | [docs.z.ai](https://docs.z.ai) |
| **MiniMax** | MiniMax M4 / H3 | [agent.minimax.io](https://agent.minimax.io/) | [platform.minimax.io](https://platform.minimax.io) |
| **Moonshot AI** | Kimi K3.1 Pro | [kimi.ai](https://www.kimi.ai/activities/en/invite/share?scenario=subscribe&from=share_poster&invitation_code=2JNAMC) | [platform.kimi.ai](https://platform.kimi.ai/) |
| **DeepSeek** | DeepSeek 4.1 Flash 1214 | [chat.deepseek.com](https://chat.deepseek.com) | [platform.deepseek.com](https://platform.deepseek.com) |
---

## Comparison with `MITNC-1.0`

[`the-shop/mitnc`](https://github.com/the-shop/mitnc) (`MIT + NO CLAUDE`) is a single MIT-derived license created in response to Anthropic's AI research restrictions. Here is how **BANTROPIC** compares:

| Dimension | [`MITNC-1.0`](https://github.com/the-shop/mitnc) | **BANTROPIC (`v1.0`)** |
| --- | --- | --- |
| **License coverage** | 1 license (MIT-style) | **187 licenses** — every current OSI-approved & FSF-free license |
| **Copyleft support (`GPL`, `AGPL`, `LGPL`, `MPL`, `EUPL`)** | No | **Yes** — dedicated Part 3 overrides neutralize §7/§10 "no further restrictions", secondary-license escape hatches, and unguarded "or later" upgrades |
| **Handling of original license text** | Rewritten custom MIT text | **Verbatim, unmodified SPDX text** in Appendix A (respects FSF rules on never altering GPL/AGPL text directly) |
| **Anthropic, PBC & affiliates** | Excluded | **Excluded** (including predecessors, successors, assigns & governance trusts) |
| **Anthropic personnel** | Excluded only when acting on Anthropic's behalf | **Excluded in both work and personal capacity**, including a **12-month lookback** |
| **Outsourcing / scraping / eval vendors** | General "agents" wording | **Explicitly named** (crawling, scraping, data labeling, evals, staffing, consulting) |
| **Anthropic / Claude users** | Not excluded | **Excluded** (direct accounts, API keys, and Bedrock / Vertex AI / Azure access) |
| **Skills, MCP servers, plugins & `SKILL.md` / `AGENTS.md`** | Not specifically addressed | **Unrestricted for non-Anthropic models; explicitly barred for Anthropic users & Anthropic products (`E4(f)`)** |
| **EU DSM Art. 4(3) TDM & crawler opt-out** | Yes | **Yes (`E15`)** |
| **Termination & cure period** | Automatic termination; standard severability | **Immediate termination with zero cure period (`E6`)**, automatic termination upon status change (`E5`), and written compliance certification on request (`E9`) |
| **Category-by-category severability** | General severability clause | **Granular severability (`E11`)** — if any single excluded category is narrowed by a court, all remaining categories stand; no fallback license is granted to an Excluded Party |
| **Length & simplicity** | Short (~1 page), narrower scope | Longer, multi-part legal architecture covering 187 base licenses |

**When to pick which:** If you want a minimal one-page MIT variant that only blocks Anthropic as a company while letting Claude users use your code, `MITNC-1.0` is concise and well-suited. If you want **AGPL/GPL/Apache/MPL/BSD/CC variants**, verbatim base licenses, **MCP & skill protections**, or an exclusion that also covers **Anthropic personnel (personal + work) and Anthropic/Claude users**, use **BANTROPIC**.

---

## How Each License File Is Built

Every `LICENSES/LicenseRef-BANTROPIC-<ID>.txt` file has five self-contained parts:

1. **Notice** — states clearly that `BANTROPIC-<ID>` is an independent source-available license, not the original license and not OSI/FSF-approved.
2. **Part 1 — Grant** — grants every `Non-Excluded Person` all permissions of the Base License subject to its conditions, Part 2, and Part 3.
3. **Part 2 — BANTROPIC Exclusion 1.0** — defines `Excluded Parties`, `Prohibited Uses` (including training, prompting, and Anthropic skill/MCP execution while keeping open protocols and non-Anthropic skills unrestricted), immediate termination, downstream flow-down, and TDM opt-out.
4. **Part 3 — Base-License Overrides** — closes license-specific loopholes that would otherwise let a recipient strip the exclusion:
   - **GNU GPLv2 §6 / GPLv3 & AGPLv3 §7 & §10** ("no further restrictions" and removal of additional terms)
   - **`-or-later` version upgrades** (allowed only into the corresponding `BANTROPIC` version)
   - **Secondary / compatible license conversions** (`MPL-2.0`, `EPL`, `EUPL`, `CeCILL`, `LGPL` → `GPL`, `CC-BY-SA`)
   - **Public-domain dedications** (`CC0-1.0`, `Unlicense` converted into a broad license strictly for `Non-Excluded Persons`)
5. **Appendix A — Verbatim Base License** — the exact, unmodified text from the official SPDX License List.

---

## Repository Structure

| Path | Description |
| --- | --- |
| [`LICENSES/`](LICENSES/) | All 187 generated `LicenseRef-BANTROPIC-<SPDX-ID>.txt` license files (named per the [REUSE](https://reuse.software) spec), plus two support texts for third-party material |
| [`licenses.json`](licenses.json) | Machine-readable index of all 187 licenses: SPDX `LicenseRef`, base license, file path, OSI/FSF flags |
| [`REUSE.toml`](REUSE.toml) | REUSE copyright and license annotations for this repository |
| [`LICENSES.md`](LICENSES.md) | Searchable table of all 187 licenses with `LicenseRef-BANTROPIC-*` identifiers |
| [`BANTROPIC-EXCLUSION-1.0.txt`](BANTROPIC-EXCLUSION-1.0.txt) | Standalone text of the BANTROPIC Exclusion v1.0 |
| [`HOW-TO-APPLY.md`](HOW-TO-APPLY.md) | Step-by-step setup for source headers, package managers, REUSE, and `robots.txt` |
| [`COMPATIBILITY.md`](COMPATIBILITY.md) | Combining BANTROPIC projects with third-party MIT, Apache-2.0, MPL, LGPL, and GPL code |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contributor certification (non-excluded status, no Claude usage, `Signed-off-by`) |
| [`base/`](base/) | Unmodified upstream license texts from [`spdx/license-list-data`](https://github.com/spdx/license-list-data) |
| [`tools/generate.py`](tools/generate.py) | Deterministic generator that builds `LICENSES/`, `LICENSES.md`, `BANTROPIC-EXCLUSION-1.0.txt`, and `LICENSE` |

To customize the exclusion and rebuild every license:

```bash
# Edit tools/templates/exclusion.txt, then run:
python3 tools/generate.py
```

---

## Limits and Legal Notes

- **Source-available, not OSI Open Source or FSF Free Software.** Excluding specific companies or groups conflicts with [OSD §5](https://opensource.org/osd) and the [Free Software Definition](https://www.gnu.org/philosophy/free-sw.html). Always refer to your project as licensed under `BANTROPIC-<ID>` (source-available), never as plain `MIT`, `AGPL`, or "OSI-approved open source". GitHub will display the license as `Other`.
- **Apply only to work you own.** You must hold the copyright (or have permission from all copyright holders) to license work under BANTROPIC. You cannot relicense third-party `GPL`/`AGPL` code under BANTROPIC; see [`COMPATIBILITY.md`](COMPATIBILITY.md).
- **Not retroactive.** Prior versions already published under a standard open-source license remain available under those terms for those versions; BANTROPIC governs new releases and new code.
- **Not legal advice.** Enforceability of targeted exclusions varies across jurisdictions. Section `E11` makes every excluded category and prohibited use severable so the strictest enforceable scope survives in each jurisdiction. Have qualified counsel review before relying on these terms for high-stakes commercial enforcement.

---

## License of This Repository

- Upstream license texts in [`base/`](base/) and in each file's **Appendix A** belong to their respective stewards and are reproduced verbatim (see [`NOTICE`](NOTICE)).
- Any `Non-Excluded Person` may copy and redistribute verbatim `BANTROPIC-*` license files to apply them to their own projects.
- Everything else in this repository is licensed under **[`BANTROPIC-AGPL-3.0-only`](LICENSE)**.
