# Fabrique des visuels Instagram EDLYA (posts 1080×1350, stories 1080×1920)

- `lot.json` (une entrée par jour : `post` et `story`) → `python3 build.py` rend `out/<date>-post-1.jpg` et `out/<date>-story.jpg`
  et contrôle la mise en page (texte qui touche Barnaby, blocs qui se chevauchent, « ? » seul en début de ligne, contenu trop bas).
- `python3 planche.py` assemble les planches de relecture (adapter le dictionnaire JOURS).
- `coin-post.png` et `coin-story.png` : Barnaby et son cercle, détourés des visuels du lot du 21/12 (`coins.py`).
- DA : fond #F1EAFC, violet #6B3FA0, encre #22163C, gris #595468, Poppins (Bold, Medium, Regular), bouton pilule violet, « edlya.fr » en bas.
- Gabarits de post : `liste` (4 ou 5 points numérotés, carte de 650 px) et `quiz` (vrai ou faux, sans Barnaby).
- Recréé le 24/12/2026 : les scripts des lots précédents n'étaient que dans un dossier temporaire.
