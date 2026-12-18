import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from Terrain import Terrain, Case
from Reseau import Reseau
from StrategieReseau import StrategieReseauManuelle


class TestModeManuel(unittest.TestCase):
    def test_manuelle(self):
        t = Terrain()
        t.cases = [[Case.ENTREE, Case.CLIENT]]
        r = Reseau()
        r.set_strategie(StrategieReseauManuelle())
        with patch.object(t, "get_entree", return_value=(0, 0)), patch("builtins.input", side_effect=["1", "0", "1", "2", "0", "1", "3"]), redirect_stdout(StringIO()):
            r.configurer(t)
        self.assertEqual(r.noeud_entree, 0)
        self.assertEqual(r.noeuds, {0: (0, 0), 1: (0, 1)})
        self.assertEqual(r.arcs, [(0, 1)])
        self.assertEqual(r.calculer_cout(t), 3.5)

    def test_manuelle_liaison_diagonale_refusee(self):
        t = Terrain()
        t.cases = [[Case.ENTREE, Case.VIDE], [Case.VIDE, Case.CLIENT]]
        r = Reseau()
        r.set_strategie(StrategieReseauManuelle())
        with patch.object(t, "get_entree", return_value=(0, 0)), patch("builtins.input", side_effect=["1", "1", "1", "2", "0", "1", "3"]), redirect_stdout(StringIO()):
            r.configurer(t)
        self.assertEqual(r.arcs, [])
        self.assertEqual(r.noeuds, {0: (0, 0), 1: (1, 1)})


if __name__ == "__main__":
    unittest.main()
