<p align="center">
  <img src="assets/banniere.svg" alt="Pokémon Sword and Shield Ultimate Plus – Traduction française" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/patch-en%20cours-orange" alt="Patch en cours">
  <img src="https://img.shields.io/badge/jeu%20anglais-1.2.1.2-1f6feb" alt="Version anglaise 1.2.1.2">
  <img src="https://img.shields.io/badge/versions-4-8250df" alt="4 versions">
</p>

# Pokémon Sword and Shield Ultimate Plus – Traduction française

Traduction française **non officielle** du ROM hack GBA **Pokémon Sword and Shield Ultimate Plus** 1.2.1.2, pour ses **quatre versions**, par **Shadowix84**. Elle est faite par une IA et relue par Shadowix84.

> **[Comment jouer](#comment-jouer-quand-le-patch-sortira)** · [Guides](docs/README.md) · 📖 [Pokédex](docs/pokedex/README.md) · [Signaler un bug](../../issues/new/choose) · 💬 [Discussions](../../discussions) · 🇬🇧 [In English](#in-english)

> 🚧 **Traduction en cours** : aucun patch français n'est encore disponible.

> ℹ️ **Accord** : Phantonomy, auteur de la version anglaise, **n'a pas encore validé** cette traduction française. Une demande lui a été envoyée ; cette mention sera mise à jour dès sa réponse.

**Sommaire :** [Le jeu](#le-jeu) · [Versions](#les-4-versions) · [Codes](#codes-cadeaux) · [Installation](#comment-jouer-quand-le-patch-sortira) · [Empreintes](#empreintes-des-rom) · [Guides](docs/README.md) · [FAQ](#questions-fréquentes) · [Choix de traduction](#choix-de-traduction) · [Signaler](#signaler-un-bug-ou-proposer-une-traduction) · [Liens](#liens) · [Crédits](#crédits) · [In English](#in-english)

## Avancement
| Étape | État |
|---|---|
| Analyse du jeu (4 versions) | Terminée |
| Estimation : environ 180 000 mots, 30 lots | Terminée |
| Noms, menus, combats | À faire |
| Histoire, puis descriptions et Pokédex | À faire |
| Tests en jeu et première version | À faire |

**Ampleur du travail (estimation) :** environ 180 000 mots, répartis en 30 lots.

| Lots | Contenu | Mots environ |
|---|---|---:|
| 1 et 2 | Noms, menus, combats | 10 000 |
| 3 à 10 | Histoire | 51 000 |
| 11 à 16 | Descriptions et Pokédex | 37 000 |
| 17 à 20 | Autres dialogues et descriptions | 20 000 |
| 21 à 30 | Textes peut-être jamais affichés | 61 000 |

Aucune date de sortie n’est annoncée.

## Le jeu
Tu pars de Paddoxton pour relever le Défi des Arènes de Galar, avec ton ami et rival Nabil. Au fil des combats, le phénomène Dynamax révèle une menace bien plus grande qu'un tournoi.

- Pokémon des générations 1 à 8, plus la lignée de Pomdorochi, Pondralugon et les starters de Hisui.
- L'histoire et les arènes d'Épée et Bouclier.
- L'Île Solitaire de l'Armure et les Terres Enneigées de la Couronne après la Ligue.
- Dynamax, Gigamax, Méga-Évolution, capacités Z et Ultra-Chimères.
- DexNav, course automatique avec L, nouvelles musiques, quêtes annexes et chasse aux légendaires.

## Les 4 versions
| Version | Pour qui | Différence |
|---|---|---|
| Standard | L'expérience normale | — |
| Casual | Jouer plus tranquillement | Deux vendeurs à Brasswick proposent à 1 $ des objets habituellement obtenus en trichant ; Max Repousse à 1 $ |
| Performance | Limiter les ralentissements, notamment sur matériel réel | Moins d'éléments dans le décor |
| Casual + Performance | Les deux | Les deux |

## Comment jouer (quand le patch sortira)
Il faut appliquer **deux patchs**, l'un après l'autre. Aucune ROM n'est fournie : utilise une copie de *Pokémon Rouge Feu* (USA) obtenue légalement.

1. Prends ta ROM *Pokémon Rouge Feu* (USA).
2. Applique le patch **anglais** du hack, disponible sur le [dépôt officiel](https://github.com/ddaretrogamer/sword-and-shield-ultimate-plus) ou sur [Hackdex](https://www.hackdex.app/hack/sword-and-shield-ultimate-plus).
3. Si tu veux la version *Casual* et/ou *Performance*, applique son patch sur le jeu obtenu à l'étape 2.
4. Applique le patch **français** qui correspond à ta version (page *Releases* de ce dépôt).

Outil conseillé : [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/), qui affiche aussi l'empreinte CRC32 de tes fichiers.

## Empreintes des ROM

Les empreintes ont été comparées à celles des patchs officiels ([sources](docs/sources.md)).

<details>
<summary>Vérifier sans site internet</summary>

- **Mac** : dans le Terminal, tape `shasum -a 1 ` (avec l’espace), glisse ta ROM dans la fenêtre, puis Entrée.
- **Windows** : `certutil -hashfile "chemin\de\ta\rom.gba" SHA1`

</details>

Ta ROM doit correspondre exactement à l'une de ces empreintes.

**Rouge Feu (avant le patch anglais)**

| ROM | CRC32 |
|---|---|
| Rouge Feu USA, révision 0 (1.0) | `DD88761C` |
| Rouge Feu USA, révision 1 (1.1) | `84EE4776` |

**Jeu anglais 1.2.1.2 (avant le patch français)**

| Version | CRC32 | SHA-1 | Patch français (à venir) |
|---|---|---|---|
| Standard | `D854EB09` | `afe4c8e0f9c7186860fcea5f25d8318f5d7929b9` | `SwSh_patch_[version].bps` |
| Casual | `B3287AF4` | `daa2f89934d2c0447d5271dabeba86bfba04e1fd` | `SwSh_patch_[version]_casual.bps` |
| Performance | `7E38C5C5` | `4858cc3d7b335bb5eed553861d7a4a17bad9ce2c` | `SwSh_patch_[version]_performance.bps` |
| Casual + Performance | `08E52A1A` | `932323d1fa3732d8673d1319fa86ed4df41087b9` | `SwSh_patch_[version]_casual_performance.bps` |

## Codes cadeaux

**Où les entrer :**
1. Va à **Winscor** (*Wyndon*).
2. Entre dans le **Centre Pokémon**.
3. Parle à l’**objet cadeau** ([voir à quoi il ressemble](https://i.ibb.co/vPydYTf/wyndon-gift.png)).
4. Tape le code.

<details>
<summary><b>Voir les 20 codes</b> (révèle des Pokémon)</summary>

| Code | Pokémon | Chromatique |
|---|---|---|
| `3211` | Zacian | oui |
| `4092` | Zamazenta | oui |
| `4284` | Éthernatos | oui |
| `4418` | Évoli (niveau 5) | oui |
| `4493` | Mackogneur | oui |
| `5377` | Corvaillus | oui |
| `5563` | Charmilly | oui |
| `7060` | Victini | non |
| `7268` | Meloetta | non |
| `7877` | Diancie | non |
| `7909` | Hoopa — avec le Vase Scellé | non |
| `7950` | Marshadow | non |
| `8033` | Zarude | non |
| `8992` | Melmetal | oui |
| `2023` | Dracaufeu | oui |
| `oizber` | 2 × Sylveroy (cavaliers) | oui |
| `ufhgdz` | Pikachu de Sacha | oui |
| `jsvmru` | Rayquaza | oui |
| `uhqyek` | Deoxys | oui |
| `bluestars4` | Mewtwo | oui |

</details>

## Questions fréquentes
<details><summary><b>Quelle version choisir ?</b></summary>

*Standard* est le jeu normal. *Casual* ajoute des vendeurs d'objets à 1 $. *Performance* retire des éléments du décor pour limiter les ralentissements.
</details>
<details><summary><b>Le patch français marche-t-il directement sur Rouge Feu ?</b></summary>

Non : il faut d'abord le patch anglais, et le patch français qui correspond à ta version.
</details>
<details><summary><b>Ma sauvegarde anglaise marchera-t-elle ?</b></summary>

La traduction ne vise que les textes, donc elle devrait marcher. Ce sera testé avant la première version. Fais toujours une copie de ta sauvegarde.
</details>
<details><summary><b>Et RetroAchievements ?</b></summary>

Le hack anglais n'est compatible qu'en Standard et Performance. Une ROM traduite a une empreinte différente et ne sera probablement pas reconnue.
</details>
<details><summary><b>Sur quel émulateur jouer ? Le jeu a-t-il des bugs ?</b></summary>

Voir [Installation](docs/installation.md) et [Bugs connus](docs/bugs-connus.md).
</details>

## Choix de traduction
- Tutoiement dans les dialogues, « vous » dans les menus.
- Tournures valables pour un héros comme une héroïne.
- Noms officiels français d'Épée et Bouclier (Nabil, Tarak, Sonya, Rosemary…). [Liste](docs/noms-vo-vf.md).
- Les phrases restées en portugais sont traduites.
- Français familier pour l'argot britannique, sans imiter d'accent ; onomatopées traduites.
- Les codes cadeaux ne changent pas.

## Limites prévues
- Certains noms officiels sont trop longs pour les cases du jeu : ils seront abrégés.
- Certains textes dessinés en image devront être traités à part.

## Signaler un bug ou proposer une traduction
Tout passe par les [issues](../../issues/new/choose), avec deux formulaires : **bug ou faute**, et **meilleure traduction**. Voir le [guide de contribution](CONTRIBUTING.md). Pour une question, passe par les [Discussions](../../discussions).

## Historique des versions
Aucune version publiée. Voir le [journal](CHANGELOG.md).

## Liens
- [Hack sur Hackdex](https://www.hackdex.app/hack/sword-and-shield-ultimate-plus) · [Dépôt officiel](https://github.com/ddaretrogamer/sword-and-shield-ultimate-plus) · [Fil PokéCommunity](https://www.pokecommunity.com/threads/sword-and-shield-ultimate-plus-gba-english-version-complete-1-2-1-2.526384/)
- [Wiki officiel](https://ddaretrogamer.github.io/sword-and-shield-ultimate-plus-wiki/) (en anglais) · [Discord du hack](https://discord.gg/5KaesJHx9e) (en anglais)

## Histoire du hack
PCL.G crée la première version en portugais (2020). Jean Stars la refait avec le moteur CFRU (*SwSh Ultimate*, 2023), puis PCL.G la remanie en *Ultimate Plus* (2024). Phantonomy assure les versions anglaises.

## Crédits
- **PCL.G** et **Jean Stars** : création du hack.
- **Phantonomy** : version anglaise, nouveautés et corrections.
- KingTapir, thedarkdragon11, DegelAlex, EBaruON, hyo, LibertyTwins, Shiny Miner, Compumaxx, ansh860, Zake, Rycule, Chronoyevsky (WikiGen), Skeli et l'équipe CFRU : éléments et outils du hack, cités par le dépôt officiel.
- **Shadowix84** : traduction française.

Phantonomy **n'a pas encore validé** cette traduction française ; une demande lui a été envoyée.

## Mentions
Projet de fans, gratuit et sans but lucratif, sans lien avec Nintendo, Game Freak ou The Pokémon Company. La traduction française n'est **pas encore validée** par l'auteur de la version anglaise. Aucune ROM n'est fournie : n'en partage jamais ici. Elle sera modifiée ou retirée à la demande des auteurs du jeu.

## In English
An unofficial, fan-made French translation of the GBA ROM hack **Pokémon Sword and Shield Ultimate Plus** 1.2.1.2 (Standard, Casual, Performance and Casual + Performance). It is **work in progress**: no French patch is available yet. The translation is made by an AI and reviewed by Shadowix84.

**Approval:** Phantonomy has **not yet approved** this French translation. A request has been sent; this note will be updated once he replies.

To play once released: apply the English patch from the [official repository](https://github.com/ddaretrogamer/sword-and-shield-ultimate-plus) to your own FireRed (USA) ROM, then the matching French `.bps` patch. No ROM is distributed here.

**Credits:** PCL.G and Jean Stars (original hack), Phantonomy (English version), Shadowix84 (French translation).
