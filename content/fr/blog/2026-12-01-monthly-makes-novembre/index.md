---
title: "Monthly Makes : novembre 2026"
description: "Ce qui a été fabriqué à la Starship Factory en novembre : une image faite de carrés mobiles qui montre deux scènes, une face avant pour un module LFO pour synthétiseurs Eurorack, des t-shirts du musicien bâlois Díaz et trois objets pratiques sortis de l’imprimante 3D."
date: 2026-12-01
author: "starshipfactory"
slug: "monthly-makes-novembre-2026"
translationKey: "monthly-makes-2026-11"
images:
  - "/img/blog/auxetic-squares-muenster.jpg"
categories:
  - "Projets"
tags:
  - "monthly-makes"
  - "laser"
  - "cnc"
  - "carvera"
  - "impression-3d"
  - "synthetiseur"
  - "textile"
  - "social-media"
---

Chaque semaine, quelque chose voit le jour à la Starship Factory : pendant les soirées ouvertes, le week-end, parfois
tard dans la nuit. La plupart de ces réalisations, personne ne les voit à part celles et ceux qui se trouvent dans la
pièce à ce moment-là. Nous voulons changer ça. Dans notre nouvelle série *Monthly Makes*, nous présentons chaque mois
quelques objets et projets que des invité·e·s et des membres ont construits chez nous. Novembre ouvre le bal.
<!--more-->

## Auxetic Squares : une image, deux scènes

Au premier coup d’œil, c’est un petit tableau peint composé de seize carrés de bois. Mais si tu tires sur les bords,
chaque carré pivote un peu sur lui-même, des vides en forme de losange s’ouvrent entre les pièces et l’image entière
s’agrandit. Repousse-la dans l’autre sens et les vides se referment, sauf que chaque carré a maintenant d’autres
voisins. La première image est devenue une tout autre.

{{< video src="/video/blog/auxetic-squares.mp4" poster="/img/blog/auxetic-squares-poster.jpg" label="Vidéo : les carrés sont découpés à la découpeuse laser, assemblés, peints, puis manipulés pour passer d’une scène à l’autre" >}}

Le principe derrière s’appelle *auxétique*. Normalement, un matériau s’amincit quand on l’étire, comme un élastique.
Les structures auxétiques font l’inverse : sous traction, elles s’élargissent dans toutes les directions. Les carrés
rotatifs en sont l’exemple le plus simple. Ce n’est pas que de la théorie : on s’appuie sur le même principe pour
développer par exemple des stents qui se déploient uniformément dans un vaisseau sanguin, ou des rembourrages de
protection et des semelles qui épousent la forme du corps.

L’inspiration est venue de la vidéo [This new type of illusion is really hard to make](https://www.youtube.com/watch?v=FMRi6pNAoag)
de Steve Mould. Il y montre qu’on peut peindre les deux positions fermées de façon à ce que chacune forme une image
cohérente. C’est plus difficile qu’il n’y paraît : chaque bord doit s’accorder avec ses voisins dans les deux
arrangements.

Nous avons découpé les carrés dans du bois à la [découpeuse laser XTool](/fr/laser/), nous les avons montés à partir de plusieurs couches
et reliés par les coins pour qu’ils restent mobiles. Ensuite, place au pinceau : dans une position, l’image montre un
gâteau d’anniversaire avec ses bougies sous un ciel étoilé, dans l’autre la cathédrale de Bâle (le Münster) de nuit,
avec une grande roue et un bac du Rhin. Nous avions d’abord fait générer quelques motifs par une IA, mais ces deux-là
ont été imaginés et peints entièrement à la main.

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/auxetic-squares-geburtstagskuchen.jpg" alt="Une image composée de seize carrés de bois peints sous un ciel étoilé avec des nuages. Au milieu, des bougies allumées sur un gâteau d’anniversaire aux tons rouges et orangés" caption="La première position : un gâteau d’anniversaire" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/auxetic-squares-muenster.jpg" alt="Les mêmes seize carrés, tournés autrement : ils montrent maintenant la cathédrale de Bâle et ses deux tours de nuit, une grande roue à gauche et un bateau sur le Rhin en bas à droite" caption="La deuxième position : la cathédrale de Bâle" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

## Une face avant pour un LFO Eurorack

Un synthétiseur modulaire n’est pas un appareil unique, mais un ensemble de petits modules qu’on relie librement
avec des câbles. Chaque module fait une seule chose : produire un son, le filtrer, le rendre plus fort ou plus doux.
*Eurorack* est le format le plus répandu pour ces modules. Il fixe leur hauteur, leur alimentation et les tensions
qui circulent dans les câbles. C’est pour ça que des modules de fabricants différents, y compris ceux qu’on construit
soi-même, trouvent place dans le même boîtier.

Il est question ici de l’un de ces modules : un *LFO*, un *Low Frequency Oscillator* (oscillateur basse
fréquence). Un oscillateur produit une vibration. Mais un LFO oscille en général si lentement qu’on ne l’entend même
pas comme un son. Il sert à piloter d’autres modules : branché sur le volume, le son se met à pulser (trémolo), sur
la hauteur, il se met à onduler (vibrato), sur le filtre, on obtient le fameux wah-wah. Sans modulation, un
synthétiseur sonne figé ; un LFO lui donne du mouvement.

Ce LFO produit des ondes sinusoïdales, triangulaires, carrées et en dents de scie, et le bouton *Shape* permet de
choisir la forme. Le bouton *Frequency* va d’environ 0,02 Hz, soit une oscillation toutes les cinquante secondes,
jusqu’à environ 200 Hz. Tout en bas, c’est donc une montée très lente, tout en haut déjà un bourdonnement audible.

Ce n’est pas le module lui-même qui a été fabriqué chez nous, mais sa face avant. C’est le visage d’un module
Eurorack : elle porte les boutons et les prises, les inscriptions, et c’est elle qui fixe le module dans le boîtier.
Sa hauteur est imposée par le standard, sa largeur se mesure en unités de grille, et chaque trou doit tomber
exactement là où se trouve un potentiomètre ou une prise sur le circuit imprimé derrière. Un millimètre à côté, et
plus rien ne s’emboîte. C’est pourquoi la face avant a été réalisée sur notre fraiseuse CNC [Carvera](/fr/usinage-cnc/), qui travaille avec cette précision. Il y en a plus à voir dans le [post sur Instagram](https://www.instagram.com/p/Dfm6AjUDTNm/).

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/eurorack-lfo-frontplatte-fraesen.jpg" alt="La face avant du module LFO, bridée sur un bloc de bois sur le plateau de la Carvera, avec le tuyau d’aspiration à côté" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/eurorack-lfo-modul.jpg" alt="Le module LFO avec sa nouvelle face avant, debout sur l’établi : une étroite face avant argentée avec les boutons Frequency et Shape et deux prises, des fils colorés qui sortent à l’arrière" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

## Des t-shirts de Díaz

L’[atelier textile](/fr/textile/) a aussi tourné en novembre : le musicien [Díaz](https://todoslosdiaz.com/) a imprimé
des t-shirts chez nous. Díaz est un musicien rock brésilien installé à Bâle. Il est connu pour ses concerts entraînants,
ses chansons accrocheuses et ses textes à la langue bien pendue. En novembre, il a sorti son premier album
*Save Your Soul*, qui mêle rock moderne et esthétique des années 90 et 2000, et l’a baptisé le 21 novembre avec son
groupe au complet à la Kuppel de Bâle.

Sur les shirts noirs, le titre de l’album scintille en lettres cursives faites de strass. Il les a imprimés avec la
XTool Wonderpress, une presse à chaud : elle transfère durablement un motif sur le tissu par la chaleur et la
pression. Il y en a plus à voir sur [Instagram](https://www.instagram.com/p/Dfm11BrxHQw/).

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/diaz-t-shirt-save-your-soul.jpg" alt="Un t-shirt noir avec l’inscription cursive « Save Your Soul » en strass scintillants" caption="Le titre de l’album en strass" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/diaz-mit-t-shirts.jpg" alt="Díaz assis à la Starship Factory, brandissant un t-shirt noir à l’inscription scintillante, d’autres shirts terminés posés sur le canapé à côté de lui" caption="Díaz avec les shirts tout juste pressés" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

## Trois objets sortis de l’imprimante 3D

L’[imprimante 3D](/fr/impression-3d/) est l’outil qui mène le plus vite d’un petit problème du quotidien à sa
solution. Trois exemples de ce mois montrent les deux chemins pour y arriver : concevoir soi-même, ou imprimer un
modèle tout prêt trouvé sur Internet.

### Une première : le premier modèle imprimé en 3D généré par IA à la Starship Factory

Si tu fais tourner des serveurs à la maison, tu connais le problème : les accessoires ne s’accordent jamais tout à
fait. Ce support a été conçu pour un [cluster Ceph fait de Raspberry Pi](https://github.com/max-pfeiffer/raspberry-pi-ceph-cluster).
[Ceph](https://ceph.io) est un logiciel qui réunit les disques de plusieurs ordinateurs en un seul grand espace de
stockage. Chaque fichier y est conservé en trois exemplaires, sur trois Raspberry Pi 5 différents. Si l’un d’eux tombe
en panne, les données sont toujours là et restent accessibles. Les centres de données fonctionnent sur le même
principe, avec des machines bien plus grosses. Ici, le cluster fournit du stockage à plusieurs clusters Kubernetes du
réseau domestique.

Pour que les trois Pi puissent synchroniser leurs données assez vite, chacun reçoit un adaptateur réseau USB d’UGREEN
à 2,5 gigabits par seconde. Les Pi sont installés dans un rack 10 pouces, et il n’y avait pas de place pour les
adaptateurs. Un membre a donc construit un support. Il se visse dans les trous prévus à l’origine pour un disque dur
2,5 pouces. Des écrous se logent dans des canaux intégrés à l’impression, l’adaptateur s’insère par l’arrière jusqu’à
se clipser contre une butée, et rien ne gêne le port réseau.

Personne n’a dessiné ce modèle à la main : il a été généré avec [Claude Code](https://claude.com/claude-code), un
assistant de programmation basé sur l’IA. Tout commence par une description en langage courant de ce que le support
doit faire : sur quoi il se visse, quelles vis et quels écrous il accueille, où l’adaptateur se clipse, et qu’il ne
touche le rack qu’aux points de fixation. On y ajoute les dimensions de l’adaptateur, mesurées au pied à coulisse. À
partir de là, Claude écrit un programme en Python avec la bibliothèque de CAO [build123d](https://build123d.readthedocs.io/),
qui calcule le modèle 3D et produit un fichier prêt à imprimer ainsi que des images d’aperçu. Si quelque chose ne va
pas à l’impression test, on ajuste la description et on génère à nouveau le modèle. L’avantage : toutes les cotes sont
des nombres dans le code, et si tu as un autre adaptateur, tu changes quelques valeurs et tu réimprimes. Le code est
librement disponible [sur GitHub](https://github.com/max-pfeiffer/3d-models/tree/main/models/ugreen_usb_ethernet_adapter_mount).

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/ugreen-adapter-halterung.jpg" alt="Le support en filament transparent légèrement pailleté, tout juste sorti de l’imprimante : un cadre avec des fentes et quatre pieds pour les vis" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/ugreen-adapter-halterung-montiert.jpg" alt="Le support vissé sur la tôle noire du rack, avec l’adaptateur UGREEN à l’intérieur, dont le câble part vers le Raspberry Pi" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

### Une boîte pour cartes SD

Les cartes SD et microSD sont pratiques, mais assez petites pour disparaître dans n’importe quel tiroir. Cette boîte
à couvercle à charnière accueille 11 cartes SD et 16 cartes microSD, chacune dans sa propre fente. Personne chez nous
ne l’a conçue : le modèle vient de [Printables](https://www.printables.com/model/74897-sd-micro-sd-card-box-for-11-x-sd-16-x-microsd-prin),
une plateforme où chacun partage ses modèles 3D pour que d’autres les impriment. Télécharger, charger dans le slicer,
imprimer.

![Une boîte violet foncé imprimée en 3D, ouverte. À gauche, onze larges fentes pour cartes SD, à droite, deux rangées de fentes plus petites pour cartes microSD](/img/blog/sd-karten-box.jpg "De l’ordre pour les cartes SD et microSD")

### Un porte-piles modulaire

Le deuxième modèle vient lui aussi de Printables : l’[Ultimate Modular Battery Holder](https://www.printables.com/model/580458-ultimate-modular-battery-holder-aaa-aa-cr2-cr14-dr/files).
Il se compose de modules séparés pour différentes tailles de piles, des AAA et AA jusqu’à la pile 9 volts. Les modules
s’emboîtent comme des pièces de puzzle, si bien qu’on assemble exactement la combinaison dont on a besoin. Plus rien
ne roule dans tous les sens, et on voit d’un coup d’œil ce qu’il reste en stock.

![Un porte-piles jaune fluo composé de quatre modules emboîtés, avec des piles AA et AAA et deux piles 9 volts](/img/blog/batteriehalter-modular.jpg "Le porte-piles modulaire, avec des modules pour différentes tailles")

## Et toi, tu construis quoi ?

Tu as fabriqué quelque chose qui aurait sa place dans la prochaine édition de *Monthly Makes* ? Montre-le-nous lors
d’une des soirées ouvertes, le mardi et le vendredi dès 19h30, ou publie-le sur notre
[forum](https://discourse.starship-factory.ch/). Et s’il te faut d’abord un atelier pour le réaliser :
[deviens membre](/fr/devenir-membre/).
