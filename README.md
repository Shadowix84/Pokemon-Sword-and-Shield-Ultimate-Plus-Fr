![Sword and Shield Ultimate Plus — traduction française](assets/banniere.png)

# Pokémon Sword and Shield Ultimate Plus — traduction française

Traduction **non officielle** en français du ROM hack GBA *Pokémon Sword and Shield Ultimate Plus* (version anglaise 1.2.1.2), par **Shadowix84**.
Elle est **faite par une IA et relue par Shadowix84**.

> **Traduction en cours.** Aucun patch français n'est encore disponible.

**Sommaire :** [Le jeu](#le-jeu) · [Versions](#les-4-versions) · [Installation](#comment-jouer-quand-le-patch-sortira) · [Empreintes](#empreintes-des-rom) · [Guides](docs/README.md) · [FAQ](#questions-fréquentes) · [Liens](#liens) · [Crédits](#crédits)

## Avancement
| Étape | État |
|---|---|
| Analyse du jeu (4 versions) | Terminée |
| Estimation : environ 180 000 mots, 30 lots | Terminée |
| Noms, menus, combats | À faire |
| Histoire, puis descriptions et Pokédex | À faire |
| Tests en jeu et première version | À faire |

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

## Questions fréquentes
**Quelle version choisir ?** *Standard* est le jeu normal. *Casual* ajoute des vendeurs d'objets à 1 $. *Performance* retire certains personnages du décor pour alléger le jeu.

**Le patch français marche-t-il directement sur Rouge Feu ?** Non : il faut d'abord le patch anglais.

**Et RetroAchievements ?** Le hack anglais n'est compatible qu'en versions Standard et Performance. Une ROM traduite a une empreinte différente et ne sera probablement pas reconnue.

**Où trouver les Pokémon et les objets ?** Dans les [guides en français](docs/README.md).

**Le jeu a des bugs ?** Quelques-uns, déjà présents en anglais : [liste et parades](docs/bugs-connus.md).

**J'ai trouvé une erreur.** Ouvre un [signalement](../../issues/new/choose).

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

*Projet de fans, sans but lucratif, sans lien avec Nintendo, Game Freak ou The Pokémon Company. Ne partage jamais de ROM ici.*
