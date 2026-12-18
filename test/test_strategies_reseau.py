import unittest
import io
import contextlib
from unittest.mock import patch
import xmlrunner

from Terrain import Terrain, Case
from Reseau import Reseau
from StrategieReseau import StrategieReseauAuto, StrategieReseauManuelle

class TestStrategiesReseau(unittest.TestCase):

    def test_config_auto(self):
        r = Reseau()
        r.set_strategie(StrategieReseauAuto())

        t = Terrain()
        t.charger("terrains/t1.txt")
        r.configurer(t)

        self.assertTrue(r.valider_reseau())
        self.assertTrue(r.valider_distribution(t))

        t.charger("terrains/t2.txt")
        r.configurer(t)

        self.assertTrue(r.valider_reseau())
        self.assertTrue(r.valider_distribution(t))

    def test_config_manuelle(self):
        t = Terrain()
        t.cases = [
            [Case.ENTREE, Case.VIDE],
            [Case.VIDE, Case.CLIENT],
        ]
        entrees = ["1", "0", "1", "2", "0", "1", "3"]
        with patch.object(t, "get_entree", return_value=(0, 0)):
            with patch("builtins.input", side_effect=entrees):
                with contextlib.redirect_stdout(io.StringIO()):
                    r = Reseau()
                    r.set_strategie(StrategieReseauManuelle())
                    r.configurer(t)
        self.assertEqual(r.noeud_entree, 0)
        self.assertEqual(r.noeuds, {0: (0, 0), 1: (0, 1)})
        self.assertEqual(r.arcs, [(0, 1)])

    def test_config_manuelle_erreurs(self):
        t = Terrain()
        t.cases = [
            [Case.ENTREE, Case.VIDE],
            [Case.VIDE, Case.CLIENT],
        ]
        entrees = ["1", "5", "0", "1", "a", "1", "0", "0", "2", "0", "7", "9", "3"]
        with patch.object(t, "get_entree", return_value=(0, 0)):
            with patch("builtins.input", side_effect=entrees):
                with contextlib.redirect_stdout(io.StringIO()):
                    r = Reseau()
                    r.set_strategie(StrategieReseauManuelle())
                    r.configurer(t)
        self.assertEqual(r.noeuds, {0: (0, 0)})
        self.assertEqual(r.arcs, [])

if __name__ == "__main__":
    unittest.main(testRunner=xmlrunner.XMLTestRunner(output="test-reports"))
