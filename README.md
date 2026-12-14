<p align="center">
  <img src="assets/banniere.svg" alt="Pokémon Sword and Shield Ultimate Plus – Traduction française" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/patch-en%20cours-orange" alt="Patch en cours">
  <img src="https://img.shields.io/badge/accord-Phantonomy-2ea44f" alt="Accord de Phantonomy">
  <img src="https://img.shields.io/badge/sorties-d%C3%A9mo%20puis%20compl%C3%A8te-d29922" alt="Démo puis version complète">
  <img src="https://img.shields.io/badge/jeu%20anglais-1.2.1.2-1f6feb" alt="Version anglaise 1.2.1.2">
  <img src="https://img.shields.io/badge/versions-4-8250df" alt="4 versions">
</p>

# Pokémon Sword and Shield Ultimate Plus – Traduction française

Traduction française **de fans, avec l’accord de Phantonomy** (créateur de la version anglaise), du ROM hack GBA **Pokémon Sword and Shield Ultimate Plus** 1.2.1.2, pour ses **quatre versions**, par **Shadowix84**. Elle est faite par une IA et relue par Shadowix84.

> **[Comment jouer](#comment-jouer-quand-le-patch-sortira)** · [Guides](docs/README.md) · 📖 [Pokédex](docs/pokedex/README.md) · [Signaler un bug](../../issues/new/choose) · 💬 [Discussions](../../discussions) · 🇬🇧 [In English](#in-english)

> 🚧 **Traduction en cours** : aucun patch français n'est encore disponible.

> ✅ **Accord** : Phantonomy, auteur de la version anglaise, a donné son accord pour le partage de cette traduction et pour l’adaptation en français de son wiki.

**Sommaire :** [Aperçu](#aperçu) · [Le jeu](#le-jeu) · [Versions](#les-4-versions) · [Codes](#codes-cadeaux) · [Installation](#comment-jouer-quand-le-patch-sortira) · [Empreintes](#empreintes-des-rom) · [Guides](docs/README.md) · [FAQ](#questions-fréquentes) · [Choix de traduction](#choix-de-traduction) · [Signaler](#signaler-un-bug-ou-proposer-une-traduction) · [Liens](#liens) · [Crédits](#crédits) · [In English](#in-english)

## Aperçu
<p align="center">
  <img src="assets/captures/menu.png" alt="Menu principal en français" width="32%">
  <img src="assets/captures/sac.png" alt="Sac en français" width="32%">
  <img src="assets/captures/sauvegarde.png" alt="Sauvegarde en français" width="32%">
</p>

*Captures d’une version de travail : une partie du jeu est encore en anglais.*

## Avancement
Deux sorties sont prévues :
1. **Une démo** : le début du jeu, jusqu’au moment de prendre le train.
2. **La version complète**.

| Étape | État |
|---|---|
| Analyse du jeu (4 versions) | Terminée |
| Estimation : environ 180 000 mots, 30 lots | Terminée |
| Noms, menus, combats | Première passe faite, à tester |
| Démo : dialogues du début | À faire |
| Histoire, puis descriptions et Pokédex | À faire |
| Version complète | À faire |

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
- Camping, mode pseudo-aléatoire, plongée, carte de vol et Expéditions Dynamax retravaillées.

📚 [Histoire du hack, nouveautés, commandes et astuces](docs/a-propos.md)

## Les 4 versions
| Version | Pour qui | Différence |
|---|---|---|
| Standard | L'expérience normale | — |
| Casual | Jouer plus tranquillement | Deux vendeurs à Brasswick proposent à 1 $ des objets habituellement obtenus en trichant ; Max Repousse à 1 $ |
| Performance | Limiter les ralentissements, notamment sur matériel réel | Moins d'éléments dans le décor |
| Casual + Performance | Les deux | Les deux |

## Comment jouer (quand le patch sortira)
**Un seul patch**, à appliquer directement sur *Pokémon Rouge Feu* (USA). Aucune ROM n'est fournie : utilise une copie obtenue légalement.

1. Prends ta ROM *Pokémon Rouge Feu* (USA).
2. Sur la page *Releases* de ce dépôt, prends le patch qui correspond à **ta version du jeu** et à **la révision de ta ROM** (1.0 ou 1.1).
3. Applique-le avec [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/), qui affiche aussi l'empreinte CRC32 de tes fichiers.

Il n'y a pas besoin d'appliquer le patch anglais avant.

## Empreintes des ROM

Les empreintes ont été comparées à celles des patchs officiels ([sources](docs/sources.md)).

<details>
<summary>Vérifier sans site internet</summary>

- **Mac** : dans le Terminal, tape `shasum -a 1 ` (avec l’espace), glisse ta ROM dans la fenêtre, puis Entrée.
- **Windows** : `certutil -hashfile "chemin\de\ta\rom.gba" SHA1`

</details>

Ta ROM doit correspondre exactement à l'une de ces empreintes.

| ROM de départ | CRC32 |
|---|---|
| Rouge Feu USA, révision 0 (1.0) | `DD88761C` |
| Rouge Feu USA, révision 1 (1.1) | `84EE4776` |

**Quel patch prendre ?** (`[version]` = numéro de la traduction)

| Version du jeu | Rouge Feu 1.0 | Rouge Feu 1.1 |
|---|---|---|
| Standard | `SwSh_patch_[version]_1.0.bps` | `SwSh_patch_[version]_1.1.bps` |
| Casual | `SwSh_patch_[version]_casual_1.0.bps` | `SwSh_patch_[version]_casual_1.1.bps` |
| Performance | `SwSh_patch_[version]_performance_1.0.bps` | `SwSh_patch_[version]_performance_1.1.bps` |
| Casual + Performance | `SwSh_patch_[version]_casual_performance_1.0.bps` | `SwSh_patch_[version]_casual_performance_1.1.bps` |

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

Oui : un seul patch, directement sur *Rouge Feu*. Choisis celui de ta version du jeu et de la révision de ta ROM.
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

Merci à **Phantonomy** pour son accord sur la traduction et sur l’adaptation de son wiki.

## Mentions
Projet de fans, gratuit et sans but lucratif, sans lien avec Nintendo, Game Freak ou The Pokémon Company. La traduction française est partagée avec l'accord de l'auteur de la version anglaise. Aucune ROM n'est fournie : n'en partage jamais ici. Elle sera modifiée ou retirée à la demande des auteurs du jeu.

## In English
A fan-made French translation, shared with Phantonomy's permission, of the GBA ROM hack **Pokémon Sword and Shield Ultimate Plus** 1.2.1.2 (Standard, Casual, Performance and Casual + Performance). It is **work in progress**: no French patch is available yet. The translation is made by an AI and reviewed by Shadowix84.

**Approval:** Phantonomy, author of the English version, has given permission to share this translation and to translate his wiki into French.

**Releases:** first a demo (the opening area, up to taking the train), then the complete version.

To play once released: apply **one** `.bps` patch from this repository to your own FireRed (USA) ROM, choosing your game version and your ROM revision (1.0 or 1.1). No ROM is distributed here.

**Credits:** PCL.G and Jean Stars (original hack), Phantonomy (English version), Shadowix84 (French translation).
