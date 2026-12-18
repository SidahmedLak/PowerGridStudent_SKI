from Terrain import Terrain, Case


class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []


class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        from Reseau import Reseau
        r = Reseau()
        entree = t.get_entree()
        if entree in (None, (-1, -1)):
            print("Pas d'entree dans le terrain")
            return -1, {}, []
        r.ajouter_noeud(0, entree)
        r.definir_entree(0)
        fin = False
        while not fin:
            r.afficher_avec_terrain(t)
            r.afficher()
            print("Cout :", r.calculer_cout(t))
            print("1 : ajouter un noeud")
            print("2 : ajouter une liaison")
            print("3 : terminer")
            try:
                choix = input("Choix : ")
            except EOFError:
                break
            if choix == "1":
                try:
                    ligne = int(input("Ligne : "))
                    colonne = int(input("Colonne : "))
                except ValueError:
                    print("Il faut entrer un nombre entier")
                    continue
                if ligne < 0 or ligne >= len(t.cases) or colonne < 0 or colonne >= len(t[ligne]):
                    print("Cette case n'est pas dans le terrain")
                elif (ligne, colonne) in r.noeuds.values():
                    print("Il y a deja un noeud sur cette case")
                else:
                    r.ajouter_noeud(len(r.noeuds), (ligne, colonne))
            elif choix == "2":
                try:
                    n1 = int(input("Premier noeud : "))
                    n2 = int(input("Deuxieme noeud : "))
                except ValueError:
                    print("Il faut entrer un nombre entier")
                    continue
                if n1 == n2:
                    print("Il faut deux noeuds differents")
                elif n1 not in r.noeuds or n2 not in r.noeuds:
                    print("Un des noeuds n'existe pas")
                elif (min(n1, n2), max(n1, n2)) in r.arcs:
                    print("Cette liaison existe deja")
                elif not r.voisins(r.noeuds[n1], r.noeuds[n2]):
                    print("Les cases doivent etre voisines")
                else:
                    r.ajouter_arc(n1, n2)
            elif choix == "3":
                fin = True
            else:
                print("Choix invalide")
        return r.noeud_entree, r.noeuds, r.arcs


class StrategieReseauDirecte(StrategieReseau):
    """Tracé de référence : rejoindre chaque client depuis l'entrée."""
    def __init__(self, horizontal=True):
        self.horizontal = horizontal

    def configurer(self, t):
        entree = t.get_entree()
        if entree == (-1, -1):
            return -1, {}, []
        noeuds = {0: entree}
        ids = {entree: 0}
        arcs = set()
        for cible in t.get_clients():
            pos = entree
            while pos != cible:
                i, j = pos
                x, y = cible
                if j != y and (self.horizontal or i == x):
                    suivant = (i, j + (1 if y > j else -1))
                else:
                    suivant = (i + (1 if x > i else -1), j)
                u, v = suivant
                if not (0 <= u < len(t.cases) and 0 <= v < len(t.cases[u])):
                    break
                if suivant not in ids:
                    ids[suivant] = len(noeuds)
                    noeuds[ids[suivant]] = suivant
                arcs.add(tuple(sorted((ids[pos], ids[suivant]))))
                pos = suivant
        return 0, noeuds, sorted(arcs)


class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # La stratégie directe fonctionne aussi avant la fusion de l'amélioration.
        direct = StrategieReseauDirecte().configurer(t)
        try:
            from importlib import import_module
            optimiser = import_module("Optimisation").optimiser
        except ModuleNotFoundError as erreur:
            if erreur.name != "Optimisation":
                raise
            return direct
        # Le module d'optimisation est apporté par le lot validation.
        autres = StrategieReseauDirecte(False).configurer(t)
        return optimiser(t, t.get_entree(), (direct, autres))
