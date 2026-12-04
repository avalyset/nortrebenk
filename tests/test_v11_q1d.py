# SPDX-License-Identifier: AGPL-3.0-or-later
"""Tester for harness/v11/analyse.py og kjor_v11.py, uten Docker og modellkall."""
import collections
import fractions
import importlib.util
import itertools
import json
import pathlib
import random
import sys
import types

import pytest

ROT = pathlib.Path(__file__).resolve().parent.parent
F = fractions.Fraction
_s = importlib.util.spec_from_file_location("ntb_v11_analyse", ROT / "harness/v11/analyse.py")
an = importlib.util.module_from_spec(_s); _s.loader.exec_module(an)


@pytest.fixture
def kv():
    sys.path.insert(0, str(ROT / "harness/v11"))
    return pytest.importorskip("kjor_v11")


def test_fortegnstest_mot_direkte_opplisting():
    rng = random.Random(1)
    for n in range(1, 10):
        for _ in range(10):
            d = [F(rng.randint(-3, 3), rng.choice([1, 2, 3])) for _ in range(n)]
            s = sum(d)
            fasit = F(sum(sum(t * x for t, x in zip(f, d)) >= s for f in itertools.product((1, -1), repeat=n)), 2 ** n)
            assert an.fortegnstest(d) == fasit


def test_fortegnstest_haandregnet_og_21_oppgaver():
    assert an.fortegnstest([F(1)] * 3) == F(1, 8)
    assert an.fortegnstest([F(0)] * 4) == 1
    assert an.fortegnstest([F(1)] * 5 + [F(0)] * 16) == F(1, 32)
    assert an.fortegnstest([]) is None


def test_holm():
    r = an.holm({"H1": F(1, 100), "H2": F(1, 25)})
    assert r["H1"]["grense"] == 0.025 and r["H2"]["grense"] == 0.05 and r["H1"]["forkastet"] and r["H2"]["forkastet"]
    r = an.holm({"H1": F(3, 100), "H2": F(1, 25)})
    assert not r["H1"]["forkastet"] and not r["H2"]["forkastet"]  # den minste stoppet
    assert an.holm({"H1": F(1, 40), "H2": F(1, 2)})["H1"]["forkastet"]  # grensen er medregnet


def lag(tmp_path, løst, pass_=(1, 2, 3)):
    sett = [json.loads(l) for l in open(ROT / "data/sett_v1.jsonl")]
    rader = []
    for p in pass_:
        for r in sett:
            o = an.v10.kort_id(r)
            for n in an.NIVÅER:
                rader.append({"pass": p, "nummer": 1, "oppgave": o, "tekstvariant": n, "arm": an.ARM, "status": "gjennomfort",
                              "loest": løst(p, o, n), "total_cost_usd": 0.1, "veggtid_s": 10.0})
    a, b = tmp_path / "k.jsonl", tmp_path / "p.jsonl"
    a.write_text("".join(json.dumps(x) + "\n" for x in rader))
    b.write_text("".join(json.dumps({"pass": p, "fullfort": True}) + "\n" for p in pass_))
    return a, b


def test_analyse_hele_veien(tmp_path):
    a, b = lag(tmp_path, lambda p, o, n: n == "N4" or (n == "N2" and o in an.OVERLAPP_OPPGAVER))
    r = an.analyse(a, b)
    assert r["komplett"] and r["tester"]["H1"]["p_eksakt"] == "1/64" and r["tester"]["H2"]["p_eksakt"] == "1/32768"
    assert r["beslutning"]["H1"]["forkastet"] and r["beslutning"]["H2"]["forkastet"]
    f = r["folsomhet_H1_uten_overlapp"]
    assert f["oppgaver"] == 15 and f["p_eksakt"] == "1"
    assert r["per_nivaa"]["N4"]["kostnad_per_loste_usd"] == 0.1 and r["per_nivaa"]["N4"]["veggtid_s"]["median"] == 10.0


def test_ingen_beslutning_uten_tre_pass(tmp_path):
    r = an.analyse(*lag(tmp_path, lambda p, o, n: n != "N1", (1, 2)))
    assert not r["komplett"] and r["beslutning"] is None


def test_skaar_er_snitt_over_pass(tmp_path):
    a, b = lag(tmp_path, lambda p, o, n: n == "N2" and p == 1)
    rader = [json.loads(l) for l in open(a)]
    assert set(an.skår(rader, "N2").values()) == {F(1, 3)}


def test_gjenskaper_v10():
    r = an.v10_kontroll()
    assert r["gjenskapt"] and r["regnet"] == 0.7857 and r["pass"] == [1, 2]


def test_overlapp_oppgavene_er_i_settet():
    ider = {an.v10.kort_id(json.loads(l)) for l in open(ROT / "data/sett_v1.jsonl")}
    assert set(an.OVERLAPP_OPPGAVER) <= ider and len(an.OVERLAPP_OPPGAVER) == 6


def test_plan(kv):
    ider = [an.v10.kort_id(json.loads(l)) for l in open(ROT / "data/sett_v1.jsonl")]
    p = kv.plan(ider)
    assert len(p) == 189 and p == kv.plan(list(reversed(ider)))
    for i in (1, 2, 3):
        mine = [(x["oppgave"], x["tekstvariant"]) for x in p if x["pass"] == i]
        assert len(mine) == len(set(mine)) == 63 and set(collections.Counter(n for _, n in mine).values()) == {21}
    assert [x["oppgave"] for x in p[:63]] != [x["oppgave"] for x in p[63:126]]


def falsk_k(tmp_path, nivå, tekst):
    o = {"repo": "r", "tittel": "T", "beskrivelse": tekst}
    d = tmp_path / nivå; d.mkdir(exist_ok=True)
    return types.SimpleNamespace(OPPG=d, oppgave=lambda oid: (o, None), lag_prompt=lambda o: f"Title: {o['tittel']}\n\nDescription:\n{o['beskrivelse']}\n",
                                 kjør=lambda oid, m, b: {"prompt_sha256": "feil"})


def test_tekstkontroll_stopper(kv, tmp_path):
    t = {("x", "N2"): ("T", "rett", kv.sha("T\n\nrett"))}
    assert kv.kontroller_tekst(falsk_k(tmp_path, "N2", "rett"), "x", "N2", t)
    with pytest.raises(kv.Stopp, match="feil sha256"):
        kv.kontroller_tekst(falsk_k(tmp_path, "N2", "galt"), "x", "N2", t)
    with pytest.raises(kv.Stopp, match="leser N1"):
        kv.kontroller_tekst(falsk_k(tmp_path, "N1", "rett"), "x", "N2", t)
    with pytest.raises(SystemExit, match="prompten i kjøringen"):
        kv.Kontrollert(falsk_k(tmp_path, "N2", "rett"), t, "N2").kjør("x", "m", "1.50")


def test_n2_liste_med_feil_sha_stopper(kv, tmp_path):
    (tmp_path / "n2_sha256.txt").write_text("0  x\n"); (tmp_path / "n2.jsonl").write_text("")
    with pytest.raises(kv.Stopp, match="n2_sha256.txt"):
        kv.les_tekster(tmp_path / "n2.jsonl")


def test_kjor_krever_registrering(kv, tmp_path):
    if (ROT / "PREREG_V11_DOI.txt").exists():
        pytest.skip("PREREG_V11_DOI.txt finnes")
    with pytest.raises(kv.Stopp, match="PREREG_V11_DOI"):
        kv.kjør(tmp_path)
