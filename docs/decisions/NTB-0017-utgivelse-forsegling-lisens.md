# NTB-0017: Release, sealing and licence for v1.1

- Status: proposed 2026-11-21 (draft, not frozen)

## Context

The v1.0 files hold operational details from the account pages and the machine, and they cannot be withdrawn:

- balance-derived budget figures: data/roykprove/budsjett.md, RESULTATER.md, results/tabeller.md, analysis/lag_resultater.py, PREREG.md, NTB-0014;
- disk thresholds and measured free space: PREREG.md, AVVIK.md, NTB-0014, harness/agent/BRUK.md, harness/agent/kjor_p3.py, tests/test_kjor_p3.py, data/p3_kontroll.jsonl, data/plattform.json, the run files, results/p3_registrert.json, docs/frys-lesing/;
- a local path: harness/kvalitet/vurder.py.

v1.1 adds new texts (N2) and new agent output that future models could be trained on. The gold patches, test patches, test names and N4 for the same tasks are already public (data/), and the N3 lists can be rebuilt from them; N3 itself also contains N2. SWE-Bench Pro keeps two subsets private. The commercial set comes from startup repositories «which we cannot release for legal reasons», and «we keep it private but report results publicly in this paper» (§3.3). The held-out set is kept «private to test for overfitting in the future» (§3.3). The leaderboard (labs.scale.com/leaderboard/swe_bench_pro, reached through scale.com/leaderboard/swe_bench_pro_public, read 2026-11-21) says of the held-out set that «the results for this set will not be published on the public leaderboards», and of the private commercial set that its results «are reported on a separate Leaderboard».

## Decision

This ADR settles what is published, and in what form, before the first v1.1 text is written.

Published: the method, the preregistration, the code, aggregate and per-task numbers, the leak count per task (NTB-0016), and the deviations and ratios from the cost check (NTB-0015).

Not published, and not written in any new file in the repository: balances, account amounts, account IDs, disk limits with measured values, free space, local paths, and budget figures beyond the total cost of the study.

Sealed: the blind texts (N2), the N3 texts, and the responses and patches of each run go into an encrypted archive with a public password and a canary string, with a request not to train on them. What the seal protects in practice is N2 (also inside N3) and the agent output; only the N3 lists can be rebuilt from public data. The split follows SWE-Bench Pro: results are public, and new material that would contaminate later measurements is kept out of crawlable form. Unlike the held-out set, anyone who looks for the password can open the archive. It guards against crawling, not against a determined reader. The pattern is Smritir v1.0 (OpenSSL AES-256-CBC with PBKDF2), as given in the brief. It was not checked against the Smritir files in Q0 and is checked before the freeze.

Freeze search before each publication in v1.1. v1.0 had no pattern list on disk; its freeze was a reading by an independent agent with finding classes (docs/frys-lesing/v1_runde1.md).

- Patterns:
  - «arbeidsdisk», «ledig plass», «free space», «GiB», «Gi », «GB», «/Users/», «/Volumes», «~/», and the names of the author's local volumes (that list is kept outside the repository);
  - «saldo», «balance», «credit», «kreditt», «budsjett», «budget», «forbruksgrense», «utgiftsgrense», «spend limit»;
  - «sk-ant», «org-», «acct»;
  - amounts in USD.
- Where it runs: the unpacked tarball, nested archives, all text that scripts write, and the sealed material before encryption.
- Stop rule: a hit that carries a value (a number, path or identifier) in a category listed under «Not published» stops the publication.
- Hits that only name the policy, such as the words in this ADR and in NTB-0015, are listed but do not stop it. Neither does the funding sentence in README.md about «API credit (Max)», study costs (allowed), or a line inherited unchanged from v1.0.
- Every hit is listed with file and line in the freeze report.

Licence:

- New code in v1.1 is licensed AGPL-3.0-or-later, with a commercial licence as an addition, as in arkivklarering (not checked in Q0). v1.0 stays MIT, and that licence cannot be withdrawn. Documents and the study's own data stay CC BY 4.0.
- The third-party parts keep their licences. The five task repositories are MIT in the Expat form (data/LISENSER/), which the FSF calls «a lax, permissive non-copyleft free software license, compatible with the GNU GPL».
- Multi-SWE-bench (24f493f) is imported, not vendored, and is Apache-2.0. The FSF lists Apache-2.0 as «compatible with version 3 of the GNU GPL», and says of the AGPL that «Its terms effectively consist of the terms of GPLv3, with an additional paragraph in section 13». It also says the AGPL «is also technically not compatible with GPLv3 in a strict sense». Compatibility of Apache-2.0 with AGPL-3.0 is therefore an inference, not an FSF statement.
- Among the parts mapped in Q0 (the task repositories, Multi-SWE-bench and the study's own code and documents), none was found that cannot be combined with AGPL-3.0-or-later. The Python dependencies of the harness (anthropic, openai, google-genai, docker, duckdb) were not mapped, and they are mapped before the freeze. MIT and Apache parts keep their copyright notices and licence texts.

Zenodo: the v1.1 preregistration and v1.1 itself are deposited as new versions under the two concept DOIs, 10.5281/zenodo.24304902 (preregistration) and 10.5281/zenodo.24333972 (release). The reason is that v1.1 uses the same task set and continues the same study. A concept DOI resolves to the newest version, and each version keeps its own DOI. With `newversion`, the files inherited from the previous version are deleted in the draft before upload.

The branch `v1.1-design` is not pushed before the v1.1 preregistration is frozen.

## Alternatives considered

- Publish N2 and the run output openly. Argument against the decision: full reproducibility. Rejected because the new texts and patches would enter training data.
- Keep them private. Argument against the decision: strongest protection. Rejected because a reader could not check the texts behind the published numbers.
- Keep MIT for v1.1. Argument against the decision: one licence for the whole repository. Not chosen in this draft; the choice is the author's.
- Separate Zenodo records. Argument against the decision: the v1.1 preregistration tests new hypotheses. Rejected because the concept DOIs already tie the study's versions together.

## Consequences

The freeze report lists every hit. The repository carries two code licences (MIT for v1.0 files, AGPL-3.0-or-later for new files), marked per file.

## Sources

- Deng et al., arXiv:2509.16941v2, §3.3 (quoted above).
- Scale AI, SWE-Bench Pro leaderboard, read 2026-11-21 (quoted above).
- FSF, «Various Licenses and Comments about Them» (gnu.org/licenses/license-list.html), read 2026-11-21, entries #Expat, #apache2 and #AGPLv3.0 (quoted above).
