import argparse
from Terrain import Terrain
from Reseau import Reseau
from StrategieReseau import StrategieReseauManuelle
from Visualisation import exporter_svg


def afficher_resultat(reseau, terrain):
    valide = reseau.valider_reseau() and reseau.valider_distribution(terrain)
    print("Réseau valide :", reseau.valider_reseau())
    print("Distribution valide :", reseau.valider_distribution(terrain))
    if valide:
        print("Nombre de noeuds :", len(reseau.noeuds))
        print("Nombre d'arcs :", len(reseau.arcs))
        print("Coût : {:.1f} M€".format(reseau.calculer_cout(terrain)))
        reseau.afficher_avec_terrain(terrain)
    return valide


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Configuration de réseau électrique")
    parser.add_argument("terrain", nargs="?", default="terrains/t1.txt")
    parser.add_argument("--mode", choices=["auto", "manuel", "les-deux"], default="les-deux")
    parser.add_argument("--svg", help="Export SVG du dernier réseau valide")
    args = parser.parse_args()
    terrain = Terrain()
    terrain.charger(args.terrain)
    print("Terrain chargé :")
    terrain.afficher()
    reseau = Reseau()

    if args.mode in ("auto", "les-deux"):
        print("======= Configuration automatique")
        reseau.configurer(terrain)
        valide = afficher_resultat(reseau, terrain)
        if valide and args.svg:
            exporter_svg(terrain, reseau, args.svg)

    if args.mode in ("manuel", "les-deux"):
        print("======= Configuration manuelle")
        reseau.set_strategie(StrategieReseauManuelle())
        reseau.configurer(terrain)
        valide = afficher_resultat(reseau, terrain)
        if valide and args.svg:
            exporter_svg(terrain, reseau, args.svg)
