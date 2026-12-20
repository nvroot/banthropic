# Contributing

By submitting a contribution (a pull request, patch, issue text or any other
material) to this repository, you certify that:

1. You are not an Excluded Party under the
   [BANTROPIC Exclusion](BANTROPIC-EXCLUSION-1.0.txt). In particular, you are
   not Anthropic, not current or recent Anthropic personnel, not acting for
   Anthropic, and not a Claude user.
2. You did not use Claude or any other Anthropic product to read, write,
   review or modify your contribution or this repository.
3. You wrote the contribution yourself, or otherwise have the right to submit
   it under the terms below.
4. You license your contribution under the license of this repository
   ([`BANTROPIC-AGPL-3.0-only`](LICENSE)), and you allow the maintainers to
   distribute it under any BANTROPIC license.

Add this line to each commit message to confirm:

```text
Signed-off-by: Your Name <you@example.com>
```

`git commit -s` adds it automatically.

## Changing the licenses

The exclusion lives in `tools/templates/exclusion.txt` and the per-license
overrides in `tools/generate.py`. Do not edit the files in `LICENSES/`
directly; change the sources and run `python3 tools/generate.py`. Never edit
the files in `base/`; they must stay identical to the SPDX License List.
