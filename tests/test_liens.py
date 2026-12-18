"""Tests de bin/liens : les liens internes des règles, et leurs ancres.

    python3 -m unittest discover -s tests

Les règles se citent par ancres (`poly.md#p4--…`) : un lien mort passe inaperçu
au rendu. Ces tests vérifient que le script calcule les ancres comme GitHub et
qu'il signale ce qu'il doit signaler.
"""

import contextlib
import importlib.machinery
import importlib.util
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "bin" / "liens"
chargeur = importlib.machinery.SourceFileLoader("liens", str(SCRIPT))
spec = importlib.util.spec_from_loader("liens", chargeur)
liens = importlib.util.module_from_spec(spec)
chargeur.exec_module(liens)


class Ancre(unittest.TestCase):
    def test_comme_github(self):
        for titre, attendu in [
            ("Règles communes", "règles-communes"),
            ("P4 — Une transition par section", "p4--une-transition-par-section"),
            ("La commande `\\ocotsref`", "la-commande-ocotsref"),
            ("**Gras** et *italique*", "gras-et-italique"),
            ("Voir [la règle](poly.md#p1)", "voir-la-règle"),
            ("Pourquoi ? Parce que !", "pourquoi--parce-que-"),
            ("snake_case et tirets-courts", "snake_case-et-tirets-courts"),
            ("  Espaces autour  ", "espaces-autour"),
        ]:
            with self.subTest(titre=titre):
                self.assertEqual(liens.ancre(titre), attendu)

    def test_titres_en_double_numerotes(self):
        self.assertEqual(liens.ancres(["# Le corpus", "texte", "## Le corpus", "### Le corpus"]),
                         {"le-corpus", "le-corpus-1", "le-corpus-2"})

    def test_titres_dans_un_bloc_de_code_ignores(self):
        lignes = ["# Titre", "```bash", "# un commentaire", "```", "~~~", "## Pas un titre", "~~~"]
        self.assertEqual(liens.ancres(lignes), {"titre"})


class Commande(unittest.TestCase):
    """Le script sur un dossier de règles écrit par le test."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="liens-test-"))
        self.addCleanup(shutil.rmtree, self.racine, True)
        self.addCleanup(setattr, liens, "RACINE", liens.RACINE)
        liens.RACINE = str(self.racine)

    def regles(self, **fichiers):
        for nom, texte in fichiers.items():
            (self.racine / f"{nom}.md").write_text(texte, encoding="utf-8")

    def verifier(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = liens.main()
        return rc, out.getvalue().splitlines(), err.getvalue()

    def test_liens_vivants(self):
        self.regles(poly="# Poly\n\n## P1 — Les titres\n\nVoir [P1](#p1--les-titres).\n",
                    td="# TD\n\nVoir [P1](poly.md#p1--les-titres), [le poly](poly.md), "
                       "[GitHub](https://github.com/x#y), [écrire](mailto:a@b).\n")
        self.assertEqual(self.verifier(), (0, [], "2 fichiers, 0 lien(s) mort(s)\n"))

    def test_ancre_morte_avec_sa_ligne(self):
        self.regles(poly="# Poly\n\n## P1 — Les titres\n",
                    td="# TD\n\nligne 3\nVoir [P1](poly.md#p1-les-titres).\n")
        rc, morts, err = self.verifier()
        self.assertEqual((rc, morts), (1, ["td.md:4: ancre morte -> poly.md#p1-les-titres"]))
        self.assertIn("1 lien(s) mort(s)", err)

    def test_ancre_morte_dans_le_meme_fichier(self):
        self.regles(poly="# Poly\n\nVoir [plus bas](#absente).\n")
        self.assertEqual(self.verifier()[1], ["poly.md:3: ancre morte -> #absente"])

    def test_fichier_absent(self):
        self.regles(poly="# Poly\n\nVoir [le TD](td.md#q1) et [l'examen](exam.md).\n")
        rc, morts, _ = self.verifier()
        self.assertEqual((rc, morts), (1, ["poly.md:3: fichier absent -> td.md#q1",
                                           "poly.md:3: fichier absent -> exam.md"]))

    def test_lien_vers_le_deuxieme_titre_en_double(self):
        self.regles(exam="# Examen\n\n## Le corpus\n\n## Le corpus\n",
                    td="Voir [le second](exam.md#le-corpus-1).\n")
        self.assertEqual(self.verifier()[0], 0)

    def test_ancre_d_un_commentaire_de_code_n_existe_pas(self):
        # Une ligne `# relais` dans un bloc bash ne crée pas d'ancre `relais`.
        self.regles(poly="# Poly\n\n```bash\n# relais\n```\n\nVoir [relais](#relais).\n")
        self.assertEqual(self.verifier()[1], ["poly.md:7: ancre morte -> #relais"])

    def test_lien_dans_un_bloc_de_code_non_verifie(self):
        self.regles(poly="# Poly\n\n```markdown\nVoir [P9](absent.md#p9).\n```\n")
        self.assertEqual(self.verifier()[0], 0)

    def test_fichier_non_markdown_lie(self):
        (self.racine / "bin").mkdir()
        (self.racine / "bin" / "verifier").write_text("#!/bin/sh\n")
        self.regles(poly="Voir [le script](bin/verifier).\n")
        self.assertEqual(self.verifier()[0], 0)


class Depot(unittest.TestCase):
    def test_les_regles_du_depot_n_ont_pas_de_lien_mort(self):
        r = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
