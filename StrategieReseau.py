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


class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # TODO
        return -1, {}, []
