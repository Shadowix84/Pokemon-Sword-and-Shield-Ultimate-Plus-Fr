# Installation, émulateurs et sauvegardes

## Quelle version choisir ?

```mermaid
flowchart TD
    A{"Envie d'objets rares et de vitamines<br>faciles et pas chers ?"}
    A -- Oui --> B{"Jeu sur GBA ou 3DS,<br>ou peur des ralentissements ?"}
    A -- Non --> C{"Jeu sur GBA ou 3DS,<br>ou peur des ralentissements ?"}
    B -- Oui --> D["Casual + Performance"]
    B -- Non --> E["Casual"]
    C -- Oui --> F["Performance"]
    C -- Non --> G["Standard"]
```

*D’après le schéma du [dépôt officiel](https://github.com/ddaretrogamer/sword-and-shield-ultimate-plus).*

## Quelle ROM de Rouge Feu ?
Les deux révisions américaines fonctionnent : il existe un patch anglais pour la **1.0** et un autre pour la **1.1**, et les deux donnent exactement le même jeu. Si tu ne connais pas ta révision, essaie un patch ; s’il est refusé, prends l’autre.

## Installer le jeu
1. Procure-toi légalement ta propre ROM de *Pokémon Rouge Feu* (USA).
2. Ouvre [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/).
3. Choisis ta ROM, puis le patch anglais du hack (`.bps`), et applique-le.
4. Facultatif : applique le patch *Casual*, *Performance* ou les deux sur le résultat.
5. Quand il sortira, applique le patch français correspondant à ta version.

Vérifie les [empreintes CRC32](../README.md#empreintes-des-rom) si un patch est refusé.

## Où jouer (conseils du wiki)
| Appareil | Conseil |
|---|---|
| Ordinateur (Windows) | mGBA |
| Android | Pizza Boy, Lemuroid ou RetroArch (cœur mGBA) |
| iOS | RetroArch (cœur mGBA) |
| Consoles portables Linux | RetroArch (cœur mGBA) |
| Matériel réel | Cartouche flash (EZ Flash, EverDrive), de préférence avec un patch *Performance* |

Le wiki signale que les émulateurs dans le navigateur (comme Eclipse) ne conviennent pas, et que les cartouches R4 ou GBARunner sur DSi posent des problèmes.

## Garder sa sauvegarde après une mise à jour
1. Fais une **sauvegarde dans le jeu** (pas seulement un état de l’émulateur).
2. Copie le fichier `.sav`.
3. Patche une ROM *Rouge Feu* propre avec la nouvelle version.
4. Donne à la copie du `.sav` **exactement le même nom** que la nouvelle ROM.

Garde toujours une copie de l’ancienne sauvegarde.

---
*Adapté en français du [wiki officiel](https://ddaretrogamer.github.io/sword-and-shield-ultimate-plus-wiki/) du hack (non officiel). [Retour aux guides](README.md)*
