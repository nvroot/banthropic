# How to apply a BANTROPIC license

## 1. Check that you can

You need to hold the copyright to everything you license, or have written
permission from every copyright holder. For an existing project with outside
contributors, that means every contributor's consent or a contributor
agreement that allows relicensing. Third-party dependencies keep their own
licenses; see [`COMPATIBILITY.md`](COMPATIBILITY.md).

## 2. Add the license file

Copy the license you chose from [`LICENSES/`](LICENSES/) to the root of your
project as `LICENSE`, unchanged:

```sh
cp LICENSES/LicenseRef-BANTROPIC-AGPL-3.0-only.txt /path/to/your-project/LICENSE
```

Do not edit the license text. Put your own copyright notice in a separate
`NOTICE` or `COPYRIGHT` file, or at the top of your README. That notice
fills in placeholders such as `<year>` and `<copyright holders>` in the
appendix.

If you follow the [REUSE](https://reuse.software) convention, copy the file
into your project's `LICENSES/` directory under its exact SPDX name. The files
in this repository's `LICENSES/` directory are already named that way, so no
renaming is needed:

```sh
mkdir -p LICENSES
cp LICENSES/LicenseRef-BANTROPIC-AGPL-3.0-only.txt /path/to/your-project/LICENSES/
```

Then use `SPDX-License-Identifier: LicenseRef-BANTROPIC-AGPL-3.0-only` in your
file headers or in a `REUSE.toml`. See this repository's
[`REUSE.toml`](REUSE.toml) for an example.

## 3. Add file headers

Custom licenses must use the `LicenseRef-` prefix in SPDX expressions.

```c
// Copyright (C) 2026 Your Name
// SPDX-License-Identifier: LicenseRef-BANTROPIC-AGPL-3.0-only
//
// Licensed under BANTROPIC-AGPL-3.0-only; see the LICENSE file.
// No rights are granted to Anthropic, its personnel or agents, Claude users,
// or any Anthropic product. This file must not be provided to or used with
// Claude or any other Anthropic product.
```

```python
# Copyright (C) 2026 Your Name
# SPDX-License-Identifier: LicenseRef-BANTROPIC-MIT
#
# Licensed under BANTROPIC-MIT; see the LICENSE file.
# No rights are granted to Anthropic, its personnel or agents, Claude users,
# or any Anthropic product. This file must not be provided to or used with
# Claude or any other Anthropic product.
```

## 4. Say so in your README

```markdown
## License

Licensed under [BANTROPIC-AGPL-3.0-only](LICENSE): the GNU AGPL v3 terms,
for everyone except Anthropic, its personnel and agents, Claude users, and
Anthropic products, none of whom may use this project in any way. This is a
source-available license, not an OSI-approved open source license.
```

## 5. Package metadata

Use the SPDX expression where your ecosystem allows custom identifiers, and
point to the file where it does not:

| Ecosystem | Setting |
| --- | --- |
| npm (`package.json`) | `"license": "SEE LICENSE IN LICENSE"` |
| Python (`pyproject.toml`) | `license = { file = "LICENSE" }` |
| Cargo (`Cargo.toml`) | `license-file = "LICENSE"` |
| Go | the `LICENSE` file at the module root |
| Maven (`pom.xml`) | `<license><name>LicenseRef-BANTROPIC-AGPL-3.0-only</name><url>...</url></license>` |

## 6. Block Anthropic crawlers on your websites

The license already forbids Anthropic crawlers, but a `robots.txt` makes it
explicit for sites you control:

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: anthropic-ai
Disallow: /
```

## 7. Contributions

If you accept outside contributions, ask contributors to agree to terms like
those in [`CONTRIBUTING.md`](CONTRIBUTING.md), so that their code is under
the same BANTROPIC license and they confirm they are not excluded parties.
