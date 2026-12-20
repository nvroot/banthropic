#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 The BANTROPIC Authors
# SPDX-License-Identifier: LicenseRef-BANTROPIC-AGPL-3.0-only
"""Generate the BANTROPIC license family from verbatim SPDX base texts.

Inputs:
  tools/spdx-licenses.json         SPDX license list (metadata)
  tools/templates/exclusion.txt    BANTROPIC Exclusion source (one paragraph per line)
  base/<SPDX-ID>.txt               verbatim base license texts

Outputs:
  BANTROPIC-EXCLUSION-1.0.txt
  LICENSES/LicenseRef-BANTROPIC-<SPDX-ID>.txt   (REUSE-style file names)
  LICENSES/LicenseRef-Third-Party-License-Texts.txt
  LICENSES/CC0-1.0.txt             (license of tools/spdx-licenses.json)
  LICENSES.md
  licenses.json                    (machine-readable index)
  LICENSE                          (this repository's own license)
"""

import json
import re
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
BASE = ROOT / "base"
OUT = ROOT / "LICENSES"
WIDTH = 78
VERSION = "1.0"
REPO_LICENSE_ID = "AGPL-3.0-only"
RULE = "=" * WIDTH


def repo_preamble():
    return "\n".join([
    RULE,
    "LICENSE OF THIS REPOSITORY",
    RULE,
    "",
    paras(
        f"This repository is licensed under BANTROPIC-{REPO_LICENSE_ID}, "
        f"the license text that follows this notice. See NOTICE for "
        f"third-party material.",
        "Exception for the license texts. The files in LICENSES/ and the "
        "standalone exclusion file are license texts, intended to be "
        "copied into other projects. Applying one of them to your own "
        "project, whether public or private, does not place your project "
        f"under BANTROPIC-{REPO_LICENSE_ID} or under any license other "
        "than the one you chose. Any Non-Excluded Person may copy and "
        "distribute those files verbatim, without modification, for that "
        "purpose, subject to the BANTROPIC Exclusion. Modified copies "
        "must not be called \"BANTROPIC\". No Excluded Party is granted "
        "this permission. The third-party texts in base/ remain subject "
        "to their own terms (see NOTICE).",
    ),
    "",
    "",
])


def wrap_source(text):
    """Wrap one-paragraph-per-line source text to WIDTH columns."""
    out = []
    for line in text.strip("\n").split("\n"):
        line = line.rstrip()
        if not line:
            out.append("")
        elif line.startswith("# "):
            out.extend([line[2:].upper(), "-" * len(line[2:])])
        elif re.match(r"^\([a-z0-9]+\) ", line):
            out.append(textwrap.fill(line, WIDTH, initial_indent="    ",
                                     subsequent_indent="        "))
        elif re.match(r"^E\d+\. ", line):
            out.append(textwrap.fill(line, WIDTH, subsequent_indent="    "))
        else:
            out.append(textwrap.fill(line, WIDTH, initial_indent="    ",
                                     subsequent_indent="    "))
    return "\n".join(out)


def paras(*items):
    def fill(p):
        indent = "    " if re.match(r"^\d+\.\d+ ", p) else ""
        return textwrap.fill(p, WIDTH, subsequent_indent=indent)
    return "\n\n".join(fill(p) for p in items)


def load_ids():
    data = json.loads((TOOLS / "spdx-licenses.json").read_text())
    rows = [l for l in data["licenses"]
            if not l["isDeprecatedLicenseId"]
            and (l.get("isOsiApproved") or l.get("isFsfLibre"))]
    return sorted(rows, key=lambda l: l["licenseId"].lower())


def kind(lid):
    if lid in ("CC0-1.0", "Unlicense"):
        return "public-domain dedication"
    copyleft = ("GPL-", "AGPL-", "LGPL-", "GFDL-", "MPL-", "EPL-", "CDDL-",
                "EUPL-", "CECILL", "CC-BY-SA", "ODbL", "OSL-", "CPL-", "IPL-",
                "CPAL-", "RPL-", "MS-RL", "Sleepycat", "SPL-", "QPL-",
                "CERN-OHL-S", "CERN-OHL-W", "OSET-PL", "Motosoto", "NPL-",
                "NOSL", "APSL-", "RPSL-", "CAL-", "LiLiQ-R", "SimPL", "Nokia",
                "Zimbra", "Watcom", "CATOSL", "EUDatagrid", "LPL-", "YPL")
    if lid.startswith(copyleft):
        return "copyleft / reciprocal"
    return "permissive"


def later_version_note(lid):
    if lid.endswith("-or-later"):
        version = re.search(r"(\d+\.\d+)", lid).group(1)
        return [
            f"Version option. The Work is licensed under version {version} "
            f"of the Base License or, at the option of a Non-Excluded "
            f"Person, any later version published by its steward, in each "
            f"case only as modified by this license. Any later version is "
            f"applied as the corresponding BANTROPIC license (Section 3.3)."
        ]
    if lid.endswith("-only"):
        version = re.search(r"(\d+\.\d+)", lid).group(1)
        return [
            f"Version option. The Work is licensed under version {version} "
            f"of the Base License only. No option to follow any later "
            f"version is granted."
        ]
    return []


def specific_notes(lid):
    n = []
    if lid.startswith("GPL-2.0"):
        n += [
            "GNU GPL version 2. Section 6 (no further restrictions on the "
            "recipients' exercise of the rights granted) does not apply to "
            "the Exclusion. Section 4 (termination; parties who received "
            "copies keep their licenses) applies only to Non-Excluded "
            "Persons. Section 7 does not permit distribution to any Excluded "
            "Party. Section 9 (later versions) is subject to Section 3.3.",
        ]
    if lid.startswith(("GPL-3.0", "AGPL-3.0")):
        n += [
            "GNU GPL / AGPL version 3. The Exclusion is not an \"additional "
            "term\" or \"further restriction\" within the meaning of Section "
            "7, and no recipient may remove it. Section 8 (cure and "
            "reinstatement) does not apply to breaches of the Exclusion. "
            "Section 10 (automatic licensing of downstream recipients; no "
            "further restrictions) extends only to Non-Excluded Persons. "
            "Section 11 patent licenses do not extend to any Excluded Party. "
            "Section 12 does not permit distribution to any Excluded Party. "
            "Section 13 combinations are permitted only if the combined work "
            "remains subject to the Exclusion. Section 14 (revised versions) "
            "is subject to Section 3.3.",
        ]
    if lid.startswith("AGPL-3.0"):
        n += [
            "Remote network interaction. The obligation in Section 13 of the "
            "Base License to offer Corresponding Source to users interacting "
            "with the Program remotely does not extend to Excluded Parties, "
            "and no Excluded Party is authorized to interact with the "
            "Program (Section E8).",
        ]
    if lid.startswith(("LGPL-2.0", "LGPL-2.1")):
        n += [
            "GNU LGPL version 2.x. Section 10 (no further restrictions) does "
            "not apply to the Exclusion. The option in Section 3 to apply the "
            "ordinary GNU GPL instead is available only as the corresponding "
            "BANTROPIC-GPL license. For Section 5 and Section 6 combined "
            "works, the terms for the combined work must not permit any "
            "Excluded Party to Use the Library portion. Section 13 (revised "
            "versions) is subject to Section 3.3.",
        ]
    if lid.startswith("LGPL-3.0"):
        n += [
            "GNU LGPL version 3. Every reference in the Base License to the "
            "GNU General Public License version 3 means BANTROPIC-GPL-3.0-only "
            "(or BANTROPIC-GPL-3.0-or-later where this license is the "
            "-or-later variant). Terms for Combined Works under Section 4 "
            "must not permit any Excluded Party to Use the Library portion. "
            "Section 6 (revised versions) is subject to Section 3.3.",
        ]
    if lid.startswith("GFDL-"):
        n += [
            "GNU FDL. The requirement that no other conditions be added to "
            "those of the Base License does not apply to the Exclusion. "
            "Termination under the Base License is supplemented by Sections "
            "E5 and E6. Future versions of the Base License and, where "
            "present, the relicensing of Massive Multiauthor Collaboration "
            "Sites are subject to Section 3.3.",
        ]
    if lid.startswith("MPL-"):
        n += [
            "Mozilla Public License. The prohibition on offering or imposing "
            "terms that alter or restrict the recipients' rights in Source "
            "Code Form does not apply to the Exclusion. Distribution of a "
            "Larger Work under a Secondary License, and any new version of "
            "the Base License, are subject to Section 3.3.",
        ]
    if lid.startswith("CDDL-"):
        n += [
            "CDDL. Section 3.4 (no terms that alter or restrict the "
            "recipients' rights) does not apply to the Exclusion. Section 4 "
            "(versions of the license) is subject to Section 3.3.",
        ]
    if lid.startswith("EPL-"):
        n += [
            "Eclipse Public License. Any designation of a Secondary License, "
            "any distribution in Object Code under the Contributor's own "
            "license terms, and any new version of the Base License are "
            "subject to Sections 3.3 and E7.",
        ]
    if lid.startswith("EUPL-"):
        n += [
            "EUPL. The Copyleft clause and the Compatibility clause in "
            "Article 5, and the list of compatible licences in the Appendix, "
            "are subject to Section 3.3: distribution under any compatible "
            "licence is permitted only as the corresponding BANTROPIC "
            "license. Use of a new version of the Base License is subject to "
            "Section 3.3.",
        ]
    if lid.startswith("CECILL"):
        n += [
            "CeCILL. Any compatibility with, or relicensing under, the GNU "
            "GPL, the GNU AGPL, another CeCILL license or any other license, "
            "and any new version of the Base License, is subject to Section "
            "3.3.",
        ]
    if lid.startswith("CC-BY"):
        n += [
            "Creative Commons. The provision prohibiting downstream "
            "restrictions, and any provision prohibiting additional or "
            "different terms or conditions on Licensed Material or Adapted "
            "Material, do not apply to the Exclusion. Sui generis database "
            "rights are licensed only to Non-Excluded Persons.",
        ]
    if lid.startswith("CC-BY-SA"):
        n += [
            "ShareAlike. Any Adapter's License, including a BY-SA Compatible "
            "License, must preserve the Exclusion (Sections 3.3 and E7).",
        ]
    if lid.startswith("ODbL"):
        n += [
            "ODbL. Any Compatible Licence, and any Produced Work or Derivative "
            "Database, are subject to Sections 3.3 and E7. Database rights "
            "are licensed only to Non-Excluded Persons.",
        ]
    if lid.startswith("CERN-OHL"):
        n += [
            "CERN OHL. Rights in Sources and in Products are licensed only to "
            "Non-Excluded Persons, and no Product may be conveyed to an "
            "Excluded Party. Any later version of the Base License is "
            "subject to Section 3.3.",
        ]
    if lid.startswith("Artistic"):
        n += [
            "Artistic License. Distribution of a Modified Version or of "
            "Compiled forms under different licensing terms is subject to "
            "Sections 3.3 and E7.",
        ]
    if lid.startswith(("OFL-",)):
        n += [
            "Font Software. The Font Software, any Derivative Work and any "
            "document or product embedding the Font Software may not be "
            "provided to any Excluded Party.",
        ]
    if lid.startswith(("Apache-", "ECL-2.0")):
        n += [
            "Apache-style patent grant. The patent license in the Base "
            "License does not extend to any Excluded Party. Any additional "
            "or different license terms that You add for Your modifications "
            "must preserve the Exclusion (Section E7).",
        ]
    if lid in ("CC0-1.0", "Unlicense"):
        n += [
            "Public-domain dedication replaced. Notwithstanding the Base "
            "License, the Licensor does not waive, abandon, surrender or "
            "dedicate to the public domain any copyright, related right or "
            "other right in the Work. Every waiver or dedication in the Base "
            "License operates instead as a non-exclusive, royalty-free, "
            "worldwide license of equivalent scope granted only to "
            "Non-Excluded Persons, subject to the Exclusion. Any statement "
            "in the Base License that the Work is \"free and unencumbered\", "
            "in the public domain, or usable by \"anyone\" for any purpose "
            "is ineffective as to Excluded Parties.",
        ]
    if lid == "WTFPL":
        n += [
            "\"Do what the fuck you want to\". The permission to do anything "
            "is granted only to Non-Excluded Persons and does not include "
            "any act prohibited by Section E4.",
        ]
    if lid.startswith(("Python-", "CNRI-Python")):
        n += [
            "Python licensing stack. Each license in the Base License text "
            "(including any PSF, BeOpen, CNRI or CWI license reproduced "
            "there) is subject to the Exclusion.",
        ]
    return n


def build_license(meta, exclusion):
    lid = meta["licenseId"]
    name = meta["name"]
    base_text = (BASE / f"{lid}.txt").read_text(encoding="utf-8",
                                                  errors="replace").strip("\n")

    header = "\n".join([
        f"BANTROPIC-{lid}",
        f"{name} + BANTROPIC Exclusion {VERSION}",
        f"License version {VERSION}",
        "",
        f"SPDX-License-Identifier: LicenseRef-BANTROPIC-{lid}",
    ])

    notice = paras(
        f"This is BANTROPIC-{lid}, a custom source-available license. It is "
        f"built from the {name} (the \"Base License\"), reproduced verbatim "
        f"and unmodified in Appendix A, combined with the BANTROPIC "
        f"Exclusion {VERSION} in Part 2.",
        f"BANTROPIC-{lid} is NOT the {name}. It is not approved by the Open "
        f"Source Initiative, is not recognized as a free software license by "
        f"the Free Software Foundation, and is not published, endorsed or "
        f"sponsored by the author or steward of the Base License or by "
        f"Anthropic. Do not describe the Work as \"open source\", as "
        f"OSI-approved, or as licensed under \"{lid}\".",
    )

    part1 = paras(
        f"1.1 Grant. To each Non-Excluded Person, the Licensor grants every "
        f"right that the Base License grants, subject to every condition and "
        f"obligation of the Base License, as modified by Part 2 and Part 3.",
        "1.2 Excluded Parties. No right of any kind is granted to any "
        "Excluded Party (Section E3).",
        f"1.3 References. Every reference in the Base License to \"this "
        f"License\", \"the License\", \"this Licence\", \"this Agreement\", "
        f"\"this Public License\" or any equivalent term means this "
        f"BANTROPIC-{lid} license as a whole, including the Exclusion. Any "
        f"obligation in the Base License to provide, include, retain or "
        f"distribute a copy of the Base License or of its permission notice "
        f"is satisfied only by providing the complete text of "
        f"BANTROPIC-{lid}.",
        "1.4 Defined Terms. Terms defined in Part 2 have the same meaning "
        "throughout this license.",
    )

    part3_items = [
        "3.1 Precedence. As stated in Section E10, the Exclusion prevails "
        "over every conflicting or inconsistent provision of the Base "
        "License.",
        "3.2 No Removal. Neither the Exclusion nor this Part 3 is a "
        "\"further restriction\", \"additional term\", \"additional "
        "condition\" or \"different term\" that any recipient may remove, "
        "disregard or decline under the Base License or under any other "
        "license.",
        "3.3 Relicensing, Later Versions and Compatible Licenses. Wherever "
        "the Base License permits the Work, or any work containing it, to be "
        "used, combined, converted or distributed under a later or different "
        "version of the Base License, or under a secondary, compatible or "
        "other license, that option is available only to Non-Excluded "
        "Persons and only on condition that the Exclusion continues to apply "
        "in full to the Work. Any such license applies only in its "
        "BANTROPIC form, that is, as that license combined with the "
        "BANTROPIC Exclusion.",
        "3.4 Patents and Other Rights. Any patent license, covenant, "
        "immunity or other right granted by the Base License does not extend "
        "to any Excluded Party or to any act prohibited by Section E4.",
        "3.5 Names. The name of the Base License and the names and marks of "
        "its author or steward may be used only to identify the Base "
        "License, not to name or promote this license or the Work.",
    ]
    extra = later_version_note(lid) + specific_notes(lid)
    for i, note in enumerate(extra, start=6):
        part3_items.append(f"3.{i} {note}")
    part3 = paras(*part3_items)

    appendix_intro = paras(
        f"The following is the complete text of the Base License, {name} "
        f"(SPDX identifier {lid}), reproduced verbatim from the SPDX License "
        f"List data and not modified in any way. Any copyright in this text "
        f"belongs to its author or steward and it is reproduced under their "
        f"permissions. Where the text contains placeholders such as <year> "
        f"or <copyright holders>, they are completed by the Licensor's own "
        f"copyright notice. In case of conflict, Parts 1 to 3 prevail.",
    )

    return "\n".join([
        header, "", RULE, "NOTICE", RULE, "", notice, "",
        RULE, "PART 1 - GRANT", RULE, "", part1, "",
        RULE, "PART 2 - BANTROPIC EXCLUSION", RULE, "", exclusion, "",
        RULE, "PART 3 - PROVISIONS SPECIFIC TO THE BASE LICENSE", RULE, "",
        part3, "",
        RULE, f"APPENDIX A - BASE LICENSE: {name} ({lid})", RULE, "",
        appendix_intro, "",
        "-" * WIDTH, "", base_text, "", "-" * WIDTH, "",
        f"END OF BANTROPIC-{lid}", "",
    ])


def build_index(rows):
    lines = [
        "# BANTROPIC license index",
        "",
        f"{len(rows)} licenses: every non-deprecated license on the SPDX "
        "License List that is OSI-approved or FSF-free, each combined with "
        f"the [BANTROPIC Exclusion {VERSION}](BANTROPIC-EXCLUSION-1.0.txt).",
        "",
        "Copy the file you want into your project as `LICENSE`. The SPDX "
        "expression to use is in the last column.",
        "",
        "| License file | Based on | Type | OSI | FSF | SPDX expression |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for m in rows:
        lid = m["licenseId"]
        lines.append(
            f"| [BANTROPIC-{lid}](LICENSES/LicenseRef-BANTROPIC-{lid}.txt) "
            f"| {m['name'].replace('|', '/')} | {kind(lid)} "
            f"| {'yes' if m.get('isOsiApproved') else ''} "
            f"| {'yes' if m.get('isFsfLibre') else ''} "
            f"| `LicenseRef-BANTROPIC-{lid}` |"
        )
    lines += [
        "",
        "The OSI and FSF columns describe the *base* license only. None of "
        "the BANTROPIC licenses is OSI-approved or FSF-free.",
        "",
    ]
    return "\n".join(lines)


THIRD_PARTY_TEXT = paras(
    "Third-party license texts.",
    "The files in base/ reproduce, verbatim and unmodified, the texts of "
    "third-party licenses taken from the SPDX License List "
    "(https://github.com/spdx/license-list-data). Each text belongs to its "
    "author or steward, who retains all rights in it. The texts are "
    "reproduced here only to identify and document the licenses; they are "
    "not licensed by The BANTROPIC Authors and are not placed under any "
    "BANTROPIC license. Each text remains subject to whatever terms its "
    "author or steward applies to it.",
) + "\n"


def build_json(rows):
    out = []
    for m in rows:
        lid = m["licenseId"]
        out.append({
            "id": f"BANTROPIC-{lid}",
            "spdx": f"LicenseRef-BANTROPIC-{lid}",
            "name": f"{m['name']} + BANTROPIC Exclusion {VERSION}",
            "base_spdx": lid,
            "base_name": m["name"],
            "type": kind(lid),
            "base_osi_approved": bool(m.get("isOsiApproved")),
            "base_fsf_libre": bool(m.get("isFsfLibre")),
            "file": f"LICENSES/LicenseRef-BANTROPIC-{lid}.txt",
            "osi_approved": False,
            "source_available": True,
        })
    return {"exclusion_version": VERSION, "licenses": out}


def main():
    exclusion = wrap_source((TOOLS / "templates" / "exclusion.txt").read_text())
    (ROOT / "BANTROPIC-EXCLUSION-1.0.txt").write_text(exclusion + "\n")

    rows = load_ids()
    OUT.mkdir(exist_ok=True)
    for pattern in ("BANTROPIC-*.txt", "LicenseRef-BANTROPIC-*.txt"):
        for old in OUT.glob(pattern):
            old.unlink()
    for meta in rows:
        text = build_license(meta, exclusion)
        (OUT / f"LicenseRef-BANTROPIC-{meta['licenseId']}.txt").write_text(text)

    # REUSE support texts for third-party material in this repository.
    (OUT / "LicenseRef-Third-Party-License-Texts.txt").write_text(
        THIRD_PARTY_TEXT)
    (OUT / "CC0-1.0.txt").write_text((BASE / "CC0-1.0.txt").read_text())

    (ROOT / "LICENSES.md").write_text(build_index(rows))
    (ROOT / "licenses.json").write_text(
        json.dumps(build_json(rows), indent=2) + "\n")
    repo = (OUT / f"LicenseRef-BANTROPIC-{REPO_LICENSE_ID}.txt").read_text()
    (ROOT / "LICENSE").write_text(repo_preamble() + repo)
    print(f"generated {len(rows)} licenses")


if __name__ == "__main__":
    main()
