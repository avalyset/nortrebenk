<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# NTB-0017: Release, sealing and licence for v1.1

- Status: adopted 2026-11-21 (locked after Q0; preregistration not yet frozen)

## Context

Some v1.0 files hold operational details that cannot be withdrawn:

- balance-derived budget figures: data/roykprove/budsjett.md, RESULTATER.md, results/tabeller.md, analysis/lag_resultater.py, PREREG.md, NTB-0014;
- disk thresholds and free space: PREREG.md, AVVIK.md, NTB-0014, harness/agent/BRUK.md, harness/agent/kjor_p3.py, tests/test_kjor_p3.py, data/p3_kontroll.jsonl, data/plattform.json, the run files, results/p3_registrert.json, docs/frys-lesing/;
- a local path: harness/kvalitet/vurder.py.

v1.1 adds new text (N2) and agent output. The gold patches, test patches and N4 are already public. SWE-Bench Pro keeps its commercial set private «for legal reasons» but says «we keep it private but report results publicly in this paper», and keeps its held-out set «private to test for overfitting in the future» (§3.3).

## Decision

Settled before the first v1.1 text is written.

Published: the method, the preregistration, the code, aggregate and per-task numbers, the leak counts (NTB-0016), and the cost-check deviations in per cent.

Not published, and not written in any new file in the repository: balances, account amounts, account IDs, disk limits with measured values, free space, local paths, and budget figures beyond the total cost of the study.

Sealed:

- **What:** the N2 texts, the writer's transcripts and rejected drafts, the rubric's reasons for N2, and each run's responses and patches.
- **How:** an encrypted archive with a public password, a canary string and a request not to train on it.
- **Why:** results are public, and new material that would contaminate later measurement stays out of crawlable form. This guards against crawling, not against a determined reader.
- **Pattern:** Smritir v1.0 (OpenSSL AES-256-CBC with PBKDF2), checked against the Smritir files before the freeze.

Freeze search before each publication:

- **Patterns:**
  - disk and paths: «arbeidsdisk», «ledig plass», «free space», «GiB», «Gi », «GB», «/Users/», «/Volumes», «~/», and the author's local volume names (kept outside the repository);
  - money and account: «saldo», «balance», «credit», «kreditt», «budsjett», «budget», «forbruksgrense», «utgiftsgrense», «spend limit», «sk-ant», «org-», «acct», and amounts in USD.
- **Where:** the unpacked tarball, nested archives, script-written text, and the sealed material before encryption.
- **Stop rule:** a hit carrying a value in a «Not published» category stops the publication.
- **Disk gate:** in v1.1 files the disk gate's status reason is «diskport», without a measured value.
- **Known hits, which do not stop it:** per-run caps; words naming this policy; the README funding sentence about «API credit (Max)»; study costs; lines inherited unchanged from v1.0.
- **Report:** every hit is listed with file and line.

Licence:

- **New code:** AGPL-3.0-or-later, with a commercial licence as an addition.
- **v1.0:** stays MIT. Documents and the study's data stay CC BY 4.0.
- **Marking:** new files carry an SPDX header. LICENSE, `.zenodo.json`, `CITATION.cff` and the licence of v1.0 files changed in v1.1 are set at the Q2 freeze.
- **Third-party parts** keep their licences. The task repositories are MIT (Expat), which the FSF calls «a lax, permissive non-copyleft free software license, compatible with the GNU GPL». Multi-SWE-bench and the Python dependencies anthropic, openai, google-genai and docker are Apache-2.0, which the FSF calls «compatible with version 3 of the GNU GPL». duckdb is MIT.
- **AGPL inference:** the FSF says the AGPL's terms «effectively consist of the terms of GPLv3, with an additional paragraph in section 13», and that it «is also technically not compatible with GPLv3 in a strict sense». Apache-2.0 with AGPL-3.0 is therefore an inference. No mapped part blocks the combination.

Zenodo: the v1.1 preregistration and v1.1 go in as new versions under the concept DOIs 10.5281/zenodo.24304902 and 10.5281/zenodo.24333972, because v1.1 continues the same study on the same tasks. The inherited files are deleted in the draft before upload. The branch `v1.1-design` is not pushed before the preregistration is frozen.

## Alternatives considered

- Publish N2 and the run output openly. Argument against the decision: full reproducibility. Rejected because the new material would enter training data.
- Keep it private. Argument against the decision: strongest protection. Rejected because readers could not check the texts behind the numbers.
- Separate Zenodo records. Argument against the decision: new hypotheses. Rejected because the concept DOIs tie the versions together.

## Sources

- Deng et al., arXiv:2509.16941v2, §3.3.
- FSF, «Various Licenses and Comments about Them» (gnu.org/licenses/license-list.html), read 2026-11-21, #Expat, #apache2, #AGPLv3.0.
