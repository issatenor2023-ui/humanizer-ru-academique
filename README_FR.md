# Humaniseur russe académique — mode d'emploi

Ce dossier contient un seul skill, qui réunit les règles des dépôts les plus solides de GitHub pour le russe (smixs, Vladimir-Human, ilyautov, Antiokh) et la base de blader/humanizer, adaptées à un texte de ВКР avec notes de bas de page.

## Contenu

- **SKILL.md** — le skill lui-même : invariants à ne jamais toucher, 24 défauts à retirer, ordre de travail, cibles mesurables.
- **check_style.py** — contrôleur sans dépendance : lit un .docx ou un .txt, mesure les phrases, compte les appels de note, cherche les formules interdites, et signale les nombres ou citations qui auraient disparu entre deux versions.

## Installation

Pour un agent qui lit les skills (Claude Code, Codex, Cursor) : copiez le dossier dans le répertoire de skills de l'agent, par exemple ~/.claude/skills/humanizer-ru-academique.

Pour tout autre usage : ouvrez SKILL.md et donnez-le comme consigne système, puis demandez la réécriture par lots de 6 à 10 paragraphes.

## Contrôle

    python3 check_style.py chapitre_v12.docx
    python3 check_style.py avant.docx apres.docx

La seconde forme compare deux fichiers : elle liste les nombres, les segments entre « » et les appels de note qui existaient avant et ne sont plus là après.

## Ce que ce skill ne fait pas

Il ne garantit aucun pourcentage. Les détecteurs sont probabilistes, et sur un chapitre de prose continue le score reste haut quelle que soit la qualité des phrases. Il n'utilise ni homoglyphes ni caractères invisibles, qui déclenchent la marque « Подозрительный документ » dans l'Антиплагиат, et il refuse les chaînes de traduction qui abîment la terminologie.
