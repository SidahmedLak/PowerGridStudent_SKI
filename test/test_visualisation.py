import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from xml.etree import ElementTree
from Terrain import Terrain, Case
from Reseau import Reseau
from Visualisation import exporter_svg


class TestVisualisation(unittest.TestCase):
    def test_export_svg(self):
        t = Terrain()
        t.cases = [[Case.ENTREE, Case.CLIENT]]
        r = Reseau()
        r.ajouter_noeud(0, (0, 0))
        r.ajouter_noeud(1, (0, 1))
        r.definir_entree(0)
        r.ajouter_arc(0, 1)
        with TemporaryDirectory() as dossier:
            fichier = Path(dossier) / "reseau.svg"
            exporter_svg(t, r, fichier)
            racine = ElementTree.parse(fichier).getroot()
            ns = {"s": "http://www.w3.org/2000/svg"}
            self.assertEqual(len(racine.findall("s:rect", ns)), 2)
            self.assertEqual(len(racine.findall("s:line", ns)), 1)
            self.assertEqual(len(racine.findall("s:circle", ns)), 2)
