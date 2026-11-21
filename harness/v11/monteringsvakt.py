# SPDX-License-Identifier: AGPL-3.0-or-later
"""Monteringsvakt for v1.1 (Q1A punkt 1).

Colima-dataene ligger på et eget APFS-diskbilde, montert der miljøvariabelen `NTB_DISK` peker (settes i p1/env.sh;
stien står ikke i repoet, NTB-0017). Er bildet ikke montert, er monteringspunktet bare en tom mappe på startdisken, og
`colima start` ville laget en ny, tom VM der. Vakten stopper derfor med en klar melding hvis stien ikke er et eget montert volum: den må finnes, være et monteringspunkt, og ha et
annet enhetsnummer (st_dev) enn /.

Kalles:
- i p1/env.sh (nortrebenk-intern) når miljøet lastes, med samme regel i skall;
- av kjøreren før `colima start` (start_colima()) og før hver kjøring (kjor_agent.kjør(), kjor_agent.nett(),
  harness/v11/skriver.py og harness/v11/q1b.py).

    python3 monteringsvakt.py [sti]     # avslutter med kode 0 (OK) eller 3 (STOPP)
"""
import os
import subprocess
import sys


class IkkeMontert(SystemExit):
    """Stien er ikke et eget montert volum. Arver SystemExit slik at kjøreren stopper uten videre."""


def sti_fra_miljø():
    sti = os.environ.get("NTB_DISK")
    if not sti:
        raise IkkeMontert("STOPP monteringsvakt: NTB_DISK er ikke satt (last p1/env.sh)")
    return sti


def sjekk(sti=None):
    """(ok, melding). Ren funksjon uten sideeffekter."""
    sti = sti or sti_fra_miljø()
    if not os.path.isdir(sti):
        return False, f"{sti} finnes ikke"
    rot, her = os.stat("/").st_dev, os.stat(sti).st_dev
    if her == rot:
        return False, f"{sti} ligger på samme enhet som / (st_dev {her}); diskbildet er ikke montert"
    if not os.path.ismount(sti):
        return False, f"{sti} er ikke et monteringspunkt (st_dev {her}, / har {rot})"
    return True, f"{sti} er et eget montert volum (st_dev {her}, / har {rot})"


def vakt(sti=None):
    """Stopper kjøreren med IkkeMontert hvis stien ikke er et eget montert volum."""
    ok, melding = sjekk(sti)
    if not ok:
        raise IkkeMontert(f"STOPP monteringsvakt: {melding}. Monter diskbildet (hdiutil attach) før colima og Docker brukes.")
    return melding


def start_colima(sti=None):
    """Vakten først, deretter `colima start`. Kjøreren starter colima bare gjennom denne."""
    vakt(sti)
    r = subprocess.run(["colima", "start"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("colima start feilet: " + r.stderr[-400:])
    return vakt(sti)


if __name__ == "__main__":
    ok, melding = sjekk(sys.argv[1] if len(sys.argv) > 1 else None)
    print(("OK " if ok else "STOPP ") + melding)
    sys.exit(0 if ok else 3)
