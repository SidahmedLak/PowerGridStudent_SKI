from pathlib import Path
from Terrain import Case


def exporter_svg(t, r, fichier):
    """Exporte les cases et les arcs réels en SVG, sans bibliothèque externe."""
    taille = 30
    largeur = max((len(l) for l in t.cases), default=0) * taille
    hauteur = len(t.cases) * taille
    couleurs = {Case.VIDE: "#edf2f5", Case.OBSTACLE: "#eaa49a",
                Case.CLIENT: "#75a9e3", Case.ENTREE: "#78bd98"}
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" viewBox="0 0 {largeur} {hauteur}">']
    for i, ligne in enumerate(t.cases):
        for j, c in enumerate(ligne):
            svg.append(f'<rect x="{j*taille}" y="{i*taille}" width="{taille}" height="{taille}" fill="{couleurs[c]}" stroke="white"/>')
    for a, b in r.arcs:
        i, j = r.noeuds[a]
        k, l = r.noeuds[b]
        svg.append(f'<line x1="{j*taille+15}" y1="{i*taille+15}" x2="{l*taille+15}" y2="{k*taille+15}" stroke="#24364b" stroke-width="4" stroke-linecap="round"/>')
    for i, j in r.noeuds.values():
        svg.append(f'<circle cx="{j*taille+15}" cy="{i*taille+15}" r="4" fill="#24364b"/>')
    svg.append("</svg>")
    Path(fichier).write_text("\n".join(svg), encoding="utf-8")
