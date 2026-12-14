"""Contrôle le dépôt avant publication. Usage : python3 github/verifier_publication.py [VERSION]"""
import pathlib, re, sys
racine = pathlib.Path(__file__).resolve().parent.parent
erreurs = []
for f in racine.rglob('*'):
    if '.git' not in f.parts and f.suffix.lower() in ('.gba', '.gb', '.gbc', '.nds', '.sav', '.srm'):
        erreurs.append(f'Fichier interdit (ROM ou sauvegarde) : {f.relative_to(racine)}')
versions = sys.argv[1:] or [d.name for d in (racine / 'publication').iterdir() if d.is_dir()]
for v in versions:
    if not re.fullmatch(r'FR\d+(\.\d+)+', v):
        erreurs.append(f'Version mal écrite : {v} (attendu : FR1.2.1.3)')
        continue
    d = racine / 'publication' / v
    for nom in ('release.md', 'README.md', 'CHANGELOG.md'):
        if not (d / nom).is_file():
            erreurs.append(f'{v} : {nom} manquant')
        elif v not in (d / nom).read_text(encoding='utf-8'):
            erreurs.append(f'{v} : {nom} ne cite pas la version {v}')
    release = d / 'release.md'
    if release.is_file():
        t = release.read_text(encoding='utf-8')
        if '### Rappel' not in t:
            erreurs.append(f'{v} : rubrique « ### Rappel » manquante dans release.md')
        if '### Corrigé' in t:
            erreurs.append(f'{v} : ne pas écrire « ### Corrigé » dans release.md')
        if 'PCL.G' not in t:
            erreurs.append(f'{v} : auteur du jeu d\'origine (PCL.G) non cité dans release.md')
        autres = set(re.findall(r'FR\d+(?:\.\d+)+', t)) - {v}
        if autres:
            erreurs.append(f'{v} : autre version citée dans release.md : {", ".join(sorted(autres))}')
    patchs = [p.name for p in d.glob('*.bps')]
    if not patchs:
        erreurs.append(f'{v} : aucun patch .bps')
    for p in patchs:
        if not re.fullmatch(rf'SwSh_patch_{re.escape(v)}(_casual|_performance|_casual_performance)?_1\.[01]\.bps', p):
            erreurs.append(f'{v} : nom de patch inattendu : {p}')
for e in erreurs:
    print('ERREUR :', e)
print('Aucune erreur.' if not erreurs else f'{len(erreurs)} erreur(s).')
sys.exit(1 if erreurs else 0)
