# Compatibility

A BANTROPIC license is a different license from its base license. It adds a
restriction (the Exclusion), and many standard licenses forbid adding
restrictions. That limits what you can combine.

## Bringing third-party code into a BANTROPIC project

| Third-party code under... | Can you include it? | Notes |
| --- | --- | --- |
| Your own code | Yes | Apply any BANTROPIC license. |
| MIT, BSD, ISC, Zlib, 0BSD and similar | Yes | Keep the original notice. That code stays available to everyone, Anthropic included, from its original source; the Exclusion covers your additions and the combined distribution. |
| Apache-2.0 | Yes | Apache-2.0 section 4 allows different terms for your modifications and derivative works. Keep its `NOTICE`. |
| MPL-2.0, EPL-2.0, CDDL | As separate files only | The original files must stay under their original license without added restrictions; your own files can be BANTROPIC. |
| LGPL-2.1 / LGPL-3.0 libraries | Dynamic linking only | You may link to the library unchanged. The library itself stays LGPL. |
| GPL-2.0, GPL-3.0, AGPL-3.0 | **No** | GPLv2 section 6 and GPLv3 section 10 forbid further restrictions. Combining someone else's GPL code with a BANTROPIC license would violate the GPL. |
| CC-BY-SA, GFDL, ODbL | **No** for adaptations | ShareAlike forbids additional terms on adapted material. |

## Using BANTROPIC code in other projects

| Target project's license | Result |
| --- | --- |
| Any BANTROPIC license | Works, with the usual rules of the base licenses. |
| Standard permissive (MIT, Apache-2.0, ...) | The BANTROPIC portion keeps its Exclusion (Section E7), so the combined project is no longer purely permissive. |
| Standard GPL, AGPL or LGPL | **Not possible.** The GPL project cannot accept the Exclusion, and the Exclusion cannot be dropped. |

Consequences to expect: Linux distributions such as Debian and Fedora, and
foundations such as Apache, Eclipse and the Linux Foundation, do not accept
code under non-OSI licenses. Corporate legal teams usually block unknown
custom licenses.

## Switching an existing project

- Releases you already published under a standard license stay under that
  license for everyone, permanently. Anyone, including Anthropic, may keep
  using and forking those versions.
- New releases can use a BANTROPIC license only if every copyright holder
  agrees, or a contributor agreement already gives you the right to
  relicense.
- If your project is GPL and includes code from other people who have not
  agreed, you cannot switch it.

## Dual licensing

If you hold all the copyright, you can offer a BANTROPIC license to the
public and grant separate, negotiated licenses to anyone you choose. The
BANTROPIC license itself never grants rights to an Excluded Party.
