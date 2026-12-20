# Snap Tool

Snap Tool colle un objet sur la surface d'un autre mesh et le garde collé pendant qu'on le déplace. On peut ensuite ajuster sa hauteur, sa rotation et sa taille en direct.

## Installation

1. Copie **`snap_tool.mod`** et le dossier **`snap_tool`** dans le dossier `modules` de Maya : `C:\Users\<nom>\Documents\maya\modules`
>Note : Si le dossier `modules` n'existe pas, crée-le
2. Redémarre Maya complètement
3. Un onglet **SnapTool** apparaît dans le shelf

## Utilisation

1. Clique sur l'onglet **SnapTool** du shelf, puis sur le bouton **Snap Tool**
2. Choisis une cible dans la liste **Target**
3. Sélectionne l'objet à coller
4. Clique sur **Snap selected**
5. Ajuste l'objet en direct avec les contrôles
6. Pour reprendre le contrôle d'un objet déjà collé, sélectionne-le groupe dans l'Outliner

## Contrôles

### Définitions

- **Objet cible** : l'objet qui ne bouge pas, sur lequel on colle
- **Objet snap** : l'objet qui est collé sur l'objet cible

### Options

- **Target** : choisit l'objet cible sur lequel l'objet sélectionné sera collé
- **Offset** : contrôle la distance entre l'objet snap et la surface de l'objet cible
- **Rotation** : fait tourner l'objet snap sur lui-même, autour de la normale de la surface (son axe Y)
- **Scale** : contrôle la taille de l'objet snap, de façon uniforme
- **Follow surface** : si la case est cochée, l'objet snap suit l'orientation de la surface de l'objet cible
- **Parent to target** : met l'objet snap comme enfant de l'objet cible, pour qu'il le suive quand on le déplace

### Boutons

- **Snap selected** : colle l'objet sélectionné sur l'objet cible
- **Reset selected** : remet l'offset, la rotation et le scale de l'objet sélectionné à leurs valeurs par défaut
- **Detach selected** : détache l'objet snap sans changer sa position. Il redevient un objet normal

> Après un snap, le groupe est sélectionné automatiquement. Pour le resélectionner plus tard, clique sur l'objet dans la scène, puis appuie sur la **flèche du haut**


## Crédits

<sub>Icône : [Aimant](https://www.flaticon.com/fr/icone-gratuite/aimant_3989601) par Magnific, sur Flaticon  
Radio : [Radio](https://sketchfab.com/3d-models/radio-40b2bc3edc3a431485393ffdc020a291) par smidy, sous licence [CC BY 4.0](http://creativecommons.org/licenses/by/4.0/)  
Stickers : [Sticker Pack 1](https://sketchfab.com/3d-models/sticker-pack-1-41-stickers-1ea3bb388c504ea1a6396759f5538006) par Ellipsoid, sous licence [CC BY 4.0](http://creativecommons.org/licenses/by/4.0/)  
Antenne : [CC0 - Antenna](https://sketchfab.com/3d-models/cc0-antenna-6bc0ff4565db46ab8f7d229a5d272c12) par plaggy, sous licence [CC BY 4.0](http://creativecommons.org/licenses/by/4.0/)</sub>