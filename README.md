<p align="center">
  <img src="banthropic.png" alt="BANTHROPIC: open source, no Anthropic" width="640">
</p>

# BANTROPIC licenses

[![Licenses: 187](https://img.shields.io/badge/licenses-187-red.svg)](LICENSES.md)
[![Not OSI](https://img.shields.io/badge/OSI-not%20approved-lightgrey.svg)](#limits-you-should-know)
[![License: BANTROPIC-AGPL-3.0-only](https://img.shields.io/badge/License-BANTROPIC--AGPL--3.0--only-red.svg)](LICENSE)

Every OSI-approved and FSF-free license, rebuilt so that it applies to
everyone **except Anthropic**.

## Why this exists

These are the maintainer's own reasons and opinions, written as such. Edit
this section to say what is true for you before you reuse it.

- **Obfuscated, hard-to-read explanations.** Policies, usage rules and
  announcements are published in vague, heavily hedged wording that does not
  tell developers plainly what is and is not allowed.
- **Bans without reasons.** Accounts are closed with no specific reason
  given, so the person cannot tell what rule they broke or how to avoid
  doing it again.
- **No payback.** When an account is banned, there is no refund of the
  unused balance or subscription and no compensation for the work that was
  lost with it.
- **No meaningful appeal.** Appeals are slow, templated or unanswered.
- **One-way flow.** Public code, prose, research and benchmarks are free
  raw material for a company that can close the door on the people who
  wrote them.

If a company takes from the commons and can cut users off with no reason and
no refund, its builders should not get this project's work for free either.
The BANTROPIC licenses write that into the license itself.

Each `BANTROPIC-<license>` keeps all the permissions and obligations of the
original license (MIT, Apache-2.0, GPL, AGPL, LGPL, MPL, EUPL, CC, and the
rest), and adds the shared [BANTROPIC Exclusion](BANTROPIC-EXCLUSION-1.0.txt),
which grants **no rights at all** to:

- **Anthropic, PBC** and every company or trust it controls or that controls it.
- **Anthropic personnel**: current employees, officers, founders, interns,
  fellows, contractors, consultants and advisors, plus anyone who held one of
  those roles in the last 12 months. This applies to personal use too, not
  just use at work.
- **Anthropic agents**: anyone acting for Anthropic, such as data, crawling,
  labeling, evaluation or outsourcing vendors.
- **Claude users**: anyone who has an account, subscription, seat or API key
  for any Anthropic product (including access through Bedrock, Vertex AI,
  Azure or another platform), or who uses an Anthropic product with the work.
- **Anthropic products themselves**: Claude models, Claude.ai, Claude Code,
  the Anthropic API, and Anthropic crawlers such as ClaudeBot.

For everyone else, the license also forbids:

- training, fine-tuning or evaluating any Anthropic model on the work
- pasting it into Claude or using Claude to read or edit it
- using it as a Claude skill, MCP server, plugin, connector, hook, subagent,
  `CLAUDE.md` or project knowledge, including inside Cursor, VS Code or any
  other tool while that tool is running a Claude model
- providing it to an excluded party, or acting as a go-between for one

Using the work as a skill, MCP server or agent with any non-Anthropic model
is allowed. MCP and other open protocols are not restricted.

## What's in this repository

| Path | Contents |
| --- | --- |
| [`LICENSES/`](LICENSES/) | 187 ready-to-use license files, one per base license, e.g. [`BANTROPIC-AGPL-3.0-only.txt`](LICENSES/BANTROPIC-AGPL-3.0-only.txt) |
| [`LICENSES.md`](LICENSES.md) | Index of all licenses with SPDX expressions |
| [`BANTROPIC-EXCLUSION-1.0.txt`](BANTROPIC-EXCLUSION-1.0.txt) | The shared exclusion terms on their own |
| [`HOW-TO-APPLY.md`](HOW-TO-APPLY.md) | How to put your project under a BANTROPIC license |
| [`COMPATIBILITY.md`](COMPATIBILITY.md) | What you can and cannot combine, especially with GPL/AGPL code |
| [`base/`](base/) | The original license texts, verbatim from the SPDX License List |
| [`tools/generate.py`](tools/generate.py) | Regenerates everything from `base/` and the exclusion template |

## Comparison with MITNC-1.0

[`the-shop/mitnc`](https://github.com/the-shop/mitnc) is the closest project:
a single "MIT + No Claude" license. This is how the two compare. The
comparison is based on its README and `LICENSE` as I read them.

| | [MITNC-1.0](https://github.com/the-shop/mitnc) | BANTROPIC |
| --- | --- | --- |
| Number of licenses | 1 (MIT-based) | 187, one for every OSI/FSF base license |
| Copyleft (GPL, AGPL, LGPL, MPL, EUPL) | Not available | Yes, with overrides for each license's "no further restrictions" and "or later version" clauses |
| Base license text | Rewritten MIT-style text | Original text kept verbatim in an appendix |
| Anthropic, PBC and affiliates | Yes | Yes, including trusts, predecessors and successors |
| Personnel | Only when acting for Anthropic | Any employee, contractor, intern or advisor, current or in the last 12 months, including personal use |
| Vendors working for Anthropic | Only as "agents" | Named: data, crawling, labeling, evaluation, outsourcing |
| Claude users | No | Yes, including access through Bedrock, Vertex AI or Azure |
| Crawlers, models, products | Yes | Yes, plus prohibited-use rules for everyone else (no training on it, no pasting it into Claude, no go-betweens) |
| EU text-and-data-mining opt-out | Yes | Yes (Section E15) |
| Termination | MIT-style | Immediate, no cure period, plus automatic termination if you become excluded |
| Certification on request | No | Yes (Section E9) |
| Severability | Standard | Each excluded category stands on its own (Section E11) |
| Precedence clause | Basic | Exclusion overrides the base license and any other license (Section E10) |
| Docs | README and install snippet | Per-license index, compatibility guide, how-to-apply, contributing policy |
| OSI approved | No | No |

Where MITNC-1.0 does better:

- **It is one short page.** It is easy to read, easy to copy and easy to
  have reviewed. BANTROPIC is long, because it has to cover many base
  licenses.
- **It is narrower, so it is easier to defend.** Excluding a company and
  those acting for it is a simpler claim than excluding every Claude user and
  every former employee. If you want that narrower scope, delete the
  "Claude User" and "recent personnel" parts of the exclusion in
  `tools/templates/exclusion.txt` and regenerate.
- **It has been published longer.** This repository is new and has not been
  tested by anyone yet.

If you only need a permissive license, MITNC-1.0 is a reasonable choice. If
you need copyleft, a different base license, patent terms, or the broader
exclusion, use BANTROPIC.

## Companies you can use instead

None of these is excluded by any BANTROPIC license. Anthropic and Claude are
the only parties it names.

| Company | Model family | Link |
| --- | --- | --- |
| OpenAI | GPT, o-series | [openai.com](https://openai.com) |
| xAI | Grok | [x.ai](https://x.ai) |
| Google DeepMind | Gemini | [gemini.google.com](https://gemini.google.com) |
| Zhipu AI (Z.ai) | GLM | [z.ai](https://z.ai) |
| MiniMax | MiniMax models | [minimax.io](https://www.minimax.io) |
| Moonshot AI | Kimi | [kimi.com](https://www.kimi.com) |
| DeepSeek | DeepSeek-V / R | [deepseek.com](https://www.deepseek.com) |
| Mistral AI | Mistral, Codestral | [mistral.ai](https://mistral.ai) |
| Alibaba Cloud | Qwen | [qwen.ai](https://qwen.ai) |

Each has its own terms, pricing and data policies. Read them before you rely
on any of them, since a company can change its policies at any time.

## Picking a license

| If you want... | Use |
| --- | --- |
| Strongest copyleft, including network/SaaS use | [`BANTROPIC-AGPL-3.0-only`](LICENSES/BANTROPIC-AGPL-3.0-only.txt) |
| Classic copyleft | [`BANTROPIC-GPL-3.0-only`](LICENSES/BANTROPIC-GPL-3.0-only.txt) |
| Copyleft for libraries | [`BANTROPIC-LGPL-3.0-only`](LICENSES/BANTROPIC-LGPL-3.0-only.txt) or [`BANTROPIC-MPL-2.0`](LICENSES/BANTROPIC-MPL-2.0.txt) |
| Permissive with a patent grant | [`BANTROPIC-Apache-2.0`](LICENSES/BANTROPIC-Apache-2.0.txt) |
| Short and permissive | [`BANTROPIC-MIT`](LICENSES/BANTROPIC-MIT.txt) |
| Documentation, art or data | [`BANTROPIC-CC-BY-SA-4.0`](LICENSES/BANTROPIC-CC-BY-SA-4.0.txt) or [`BANTROPIC-ODbL-1.0`](LICENSES/BANTROPIC-ODbL-1.0.txt) |

Every other license is in [`LICENSES.md`](LICENSES.md). Then follow
[`HOW-TO-APPLY.md`](HOW-TO-APPLY.md).

## How each license file is built

1. **Notice**: says plainly that this is not the original license and not
   OSI-approved.
2. **Part 1, Grant**: gives every Non-Excluded Person all the rights of the
   base license.
3. **Part 2, Exclusion**: the full BANTROPIC Exclusion.
4. **Part 3, Overrides**: closes the escape hatches in the base license, such
   as GPLv3 section 7 (removing added restrictions), section 10 ("no further
   restrictions"), "or any later version" upgrades, secondary or compatible
   license conversion (MPL, EUPL, CeCILL, LGPL to GPL), and public-domain
   dedications (CC0, Unlicense).
5. **Appendix A**: the original license text, verbatim and unmodified.

The original text is never edited. This matters because the GNU licenses
themselves may not be changed. The FSF's guidance on derived licenses is to
use a different name and make clear the result is not the GNU license; the
`BANTROPIC-` prefix and the notice do that.

## Limits you should know

- **Not open source.** Discriminating against a person or group fails the
  [Open Source Definition](https://opensource.org/osd) (clause 5) and the
  [Free Software Definition](https://www.gnu.org/philosophy/free-sw.html).
  These are source-available licenses. Never describe your project as "MIT"
  or "AGPL" or "open source" once it uses one of them.
- **Only for code you own.** You can apply a BANTROPIC license only to code
  you hold the copyright to, or have every copyright holder's permission for.
  You cannot relicense someone else's GPL, AGPL or LGPL code this way. See
  [`COMPATIBILITY.md`](COMPATIBILITY.md).
- **No retroactive effect.** Versions you already released under a standard
  license stay available under that license to everyone, Anthropic included.
  Only new releases are covered.
- **Enforceability varies by country.** Copyright licenses that exclude
  specific companies have rarely been tested in court. The "Claude user"
  category is the broadest and the most likely to be challenged, because it
  covers a very large number of developers. If a court strikes out one
  category, Section E11 keeps the others in force. Have a lawyer in your
  jurisdiction review the license before you rely on it commercially.
- **GitHub will show "Other"** as the license, because these are custom
  licenses. That is expected.

## License of this repository

- Third-party license texts (in `base/` and in each Appendix A) belong to
  their authors and stewards and are reproduced verbatim. See [`NOTICE`](NOTICE).
- Any Non-Excluded Person may copy and distribute the BANTROPIC license
  texts verbatim to license their own works.
- Everything else (the exclusion, the overrides, the documentation and the
  tooling) is under [`BANTROPIC-AGPL-3.0-only`](LICENSE).

## Regenerating

```sh
python3 tools/generate.py
```

To change the exclusion, edit `tools/templates/exclusion.txt`. To refresh
the base texts, replace `tools/spdx-licenses.json` and `base/` with newer
copies from [spdx/license-list-data](https://github.com/spdx/license-list-data).
