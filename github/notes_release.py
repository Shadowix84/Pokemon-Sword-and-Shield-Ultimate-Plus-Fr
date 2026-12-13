"""Ajoute « ### Corrigé » (issues corrigées) juste avant « ### Rappel »."""
import json, sys
release, issues, sortie = sys.argv[1:4]
texte = open(release, encoding='utf-8').read()
liste = json.load(open(issues, encoding='utf-8'))
if liste:
    bloc = '### Corrigé\n' + ''.join(f"- {i['title']} (#{i['number']})\n" for i in liste) + '\n'
    texte = texte.replace('### Rappel', bloc + '### Rappel', 1)
open(sortie, 'w', encoding='utf-8').write(texte)
