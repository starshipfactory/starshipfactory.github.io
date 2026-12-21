---
title: "Monthly Makes: November 2026"
description: "Was im November in der Starship Factory entstanden ist: ein Bild aus beweglichen Quadraten, das zwei Motive zeigt, eine Frontplatte für ein LFO-Modul für Eurorack-Synthesizer, T-Shirts des Basler Musikers Díaz und drei praktische Teile aus dem 3D-Drucker."
date: 2026-12-01
author: "starshipfactory"
slug: "monthly-makes-november-2026"
translationKey: "monthly-makes-2026-11"
images:
  - "/img/blog/auxetic-squares-muenster.jpg"
categories:
  - "Projekte"
tags:
  - "monthly-makes"
  - "laser"
  - "cnc"
  - "carvera"
  - "3d-druck"
  - "synthesizer"
  - "textil"
  - "social-media"
---

In der Starship Factory entsteht jede Woche etwas: an den offenen Abenden, an Wochenenden, manchmal spät in der
Nacht. Das meiste davon sieht ausser den Leuten, die gerade im Raum sind, nie jemand. Das wollen wir ändern. In der
neuen Serie *Monthly Makes* stellen wir jeden Monat ein paar Dinge und Projekte vor, die Gäste und Mitglieder bei uns
gebaut haben. Den Anfang macht der November.
<!--more-->

## Auxetic Squares: ein Bild, zwei Motive

Auf den ersten Blick ist es ein kleines, gemaltes Bild aus sechzehn Holzquadraten. Zieht man aber an den Rändern,
dreht sich jedes Quadrat ein Stück um sich selbst, zwischen den Plättchen öffnen sich rautenförmige Lücken, und das
ganze Bild wird grösser. Schiebt man es in die andere Richtung wieder zusammen, schliessen sich die Lücken erneut,
nur grenzt jetzt jedes Quadrat an andere Nachbarn. Aus dem einen Bild ist ein ganz anderes geworden.

{{< video src="/video/blog/auxetic-squares.mp4" poster="/img/blog/auxetic-squares-poster.jpg" label="Video: Die Quadrate werden am Laser-Cutter ausgeschnitten, zusammengebaut, bemalt und dann zwischen den beiden Motiven hin und her bewegt" >}}

Das Prinzip dahinter heisst *auxetisch*. Normalerweise wird ein Material dünner, wenn man daran zieht, wie ein
Gummiband. Auxetische Strukturen machen das Gegenteil: Unter Zug werden sie in alle Richtungen breiter. Die
rotierenden Quadrate sind das einfachste Beispiel dafür. Ganz akademisch ist das nicht: Nach dem gleichen Prinzip
werden zum Beispiel Stents entwickelt, die sich in einem Blutgefäss gleichmässig aufweiten, oder Schutzpolster und
Schuhsohlen, die sich an den Körper anschmiegen.

Inspiration war das Video [This new type of illusion is really hard to make](https://www.youtube.com/watch?v=FMRi6pNAoag)
von Steve Mould. Er zeigt dort, dass man die beiden geschlossenen Zustände so bemalen kann, dass jeder ein eigenes,
stimmiges Bild ergibt. Das klingt einfacher, als es ist: Jede Kante muss in beiden Anordnungen zu ihren jeweiligen
Nachbarn passen.

Die Quadrate haben wir am [XTool Laser-Cutter](/laser/) aus Holz ausgeschnitten, aus mehreren Lagen zusammengesetzt und an den
Ecken beweglich miteinander verbunden. Danach kam der Pinsel: In der einen Stellung zeigt das Bild einen
Geburtstagskuchen mit Kerzen unter einem Sternenhimmel, in der anderen das Basler Münster bei Nacht, mit Riesenrad
und Rheinfähre. Ein paar Sujets hatten wir zuerst mit KI generieren lassen. Diese beiden hier sind aber von Hand
ausgedacht und von Hand gemalt.

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/auxetic-squares-geburtstagskuchen.jpg" alt="Ein Bild aus sechzehn bemalten Holzquadraten unter einem Sternenhimmel mit Wolken. In der Mitte stehen brennende Kerzen auf einem Geburtstagskuchen in warmen Rot- und Orangetönen" caption="Die erste Stellung: ein Geburtstagskuchen" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/auxetic-squares-muenster.jpg" alt="Dieselben sechzehn Quadrate, anders gedreht: Jetzt zeigen sie das Basler Münster mit seinen zwei Türmen bei Nacht, links ein Riesenrad, rechts unten ein Boot auf dem Rhein" caption="Die zweite Stellung: das Basler Münster" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

## Eine Frontplatte für ein Eurorack-LFO

Ein modularer Synthesizer besteht nicht aus einem einzigen Gerät, sondern aus vielen kleinen Modulen, die man mit
Kabeln beliebig zusammensteckt. Jedes Modul kann genau eine Sache: einen Ton erzeugen, ihn filtern, lauter oder
leiser machen. *Eurorack* ist das verbreitetste Format für solche Module. Es legt fest, wie hoch sie sind, wie sie mit
Strom versorgt werden und welche Spannungen über die Kabel laufen. Deshalb passen Module verschiedener Hersteller und
eben auch selbst gebaute in dasselbe Gehäuse.

Um eines dieser Module geht es hier: einen *LFO*, einen *Low Frequency Oscillator*. Ein Oszillator
erzeugt eine Schwingung. Ein LFO schwingt aber meist so langsam, dass man ihn gar nicht als Ton hört. Er ist dazu da,
andere Module zu steuern: Hängt man ihn an die Lautstärke, pulsiert der Klang (Tremolo), an der Tonhöhe beginnt er zu
schwanken (Vibrato), am Filter entsteht das typische Wah-Wah. Ohne Modulation klingt ein Synthesizer statisch, ein
LFO bringt Bewegung hinein.

Dieser LFO erzeugt Sinus-, Dreieck-, Rechteck- und Sägezahnschwingungen, mit dem Drehregler *Shape* wählt man die
Form. Der Regler *Frequency* reicht von etwa 0,02 Hz, also einer Schwingung alle fünfzig Sekunden, bis etwa 200 Hz.
Damit ist er ganz unten ein sehr langsamer Schwell, ganz oben schon ein hörbares Brummen.

Bei uns entstanden ist nicht das Modul selbst, sondern seine Frontplatte. Sie ist das Gesicht eines Eurorack-Moduls:
Auf ihr sitzen die Drehregler und Buchsen, auf ihr steht die Beschriftung, und mit ihr wird das Modul im Gehäuse
festgeschraubt. Die Höhe ist durch den Standard vorgegeben, die Breite wird in Rastereinheiten gemessen, und jedes
Loch muss genau dort sitzen, wo auf der Platine dahinter ein Potentiometer oder eine Buchse steckt. Schon ein
Millimeter daneben, und nichts passt mehr. Darum ist die Frontplatte auf unserer CNC-Fräse [Carvera](/cnc-bearbeitung/) entstanden, die so genau arbeitet. Mehr davon zeigt der [Beitrag auf Instagram](https://www.instagram.com/p/Dfm6AjUDTNm/).

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/eurorack-lfo-frontplatte-fraesen.jpg" alt="Die Frontplatte des LFO-Moduls ist auf einem Holzklotz im Bett der Carvera eingespannt, daneben der Schlauch der Absaugung" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/eurorack-lfo-modul.jpg" alt="Das LFO-Modul mit der neuen Frontplatte steht aufrecht auf der Werkbank: eine schmale silberne Frontplatte mit den Drehreglern Frequency und Shape und zwei Buchsen, hinten hängen bunte Kabel heraus" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

## T-Shirts von Díaz

Auch die [Textilwerkstatt](/textil/) war im November in Betrieb: Der Musiker [Díaz](https://todoslosdiaz.com/) hat bei
uns T-Shirts bedruckt. Díaz ist ein brasilianischer Rockmusiker, der in Basel lebt. Bekannt ist er für seine
mitreissenden Auftritte, eingängige Songs und spitzzüngige Texte. Im November hat er sein Debütalbum *Save Your Soul*
veröffentlicht, das modernen Rock mit der Ästhetik der 90er- und 2000er-Jahre verbindet, und es am 21. November mit
voller Band in der Kuppel Basel getauft.

Auf den schwarzen Shirts glitzert der Titel des Albums als geschwungener Schriftzug aus Strasssteinen. Gedruckt hat
er sie mit der XTool Wonderpress, einer Heisspresse: Sie überträgt ein Motiv mit Hitze und Druck dauerhaft auf den
Stoff. Mehr gibt es auf [Instagram](https://www.instagram.com/p/Dfm11BrxHQw/) zu sehen.

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/diaz-t-shirt-save-your-soul.jpg" alt="Ein schwarzes T-Shirt mit dem geschwungenen Schriftzug «Save Your Soul» aus glitzernden Strasssteinen" caption="Der Albumtitel in Strass" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/diaz-mit-t-shirts.jpg" alt="Díaz sitzt in der Starship Factory und hält ein schwarzes T-Shirt mit dem glitzernden Schriftzug hoch, neben ihm liegen weitere fertige Shirts auf dem Sofa" caption="Díaz mit den frisch gepressten Shirts" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

## Drei Dinge aus dem 3D-Drucker

Der [3D-Drucker](/3d-druck/) ist das Werkzeug, mit dem man am schnellsten von einem Alltagsproblem zur Lösung
kommt. Drei Beispiele aus diesem Monat zeigen die zwei Wege dorthin: selbst konstruieren oder ein fertiges Modell
aus dem Netz drucken.

### Eine Premiere: das erste KI-generierte 3D-Druck-Modell der Starship Factory

Wer zu Hause Server betreibt, kennt das Problem: Das Zubehör passt nie ganz zusammen. Diese Halterung ist für einen
[Ceph-Cluster aus Raspberry Pis](https://github.com/max-pfeiffer/raspberry-pi-ceph-cluster) entstanden. [Ceph](https://ceph.io)
ist eine Software, die die Festplatten mehrerer Computer zu einem einzigen grossen Speicher zusammenfasst. Jede Datei
liegt dabei dreimal vor, auf drei verschiedenen Raspberry Pi 5. Fällt einer aus, sind die Daten trotzdem noch da und
weiter erreichbar. Rechenzentren arbeiten nach demselben Prinzip, nur mit viel grösseren Maschinen. Hier bietet der
Cluster Speicher für mehrere Kubernetes-Cluster im Heimnetz.

Damit die drei Pis ihre Daten schnell genug untereinander abgleichen können, bekommt jeder einen USB-Netzwerkadapter
von UGREEN mit 2,5 Gigabit pro Sekunde. Die Pis sitzen in einem 10-Zoll-Rack, und für die Adapter gab es darin
keinen Platz. Also hat ein Mitglied eine Halterung gebaut. Sie wird an die Schraublöcher geschraubt, die eigentlich
für eine 2,5-Zoll-Festplatte gedacht sind. Muttern sitzen in eingedruckten Kanälen, der Adapter wird von hinten
eingeschoben, bis er am Anschlag einrastet, und vor der Netzwerkbuchse bleibt alles frei.

Gezeichnet hat das Modell niemand von Hand: Es wurde mit [Claude Code](https://claude.com/claude-code), einem
KI-Assistenten fürs Programmieren, erzeugt. Am Anfang steht eine Beschreibung in normalem Text, was die Halterung
können muss: woran sie festgeschraubt wird, welche Schrauben und Muttern sie aufnimmt, wo der Adapter einrastet und
dass sie das Rack nur an den Befestigungspunkten berührt. Dazu kommen die Masse des Adapters, mit der Schieblehre
gemessen. Daraus schreibt Claude ein Programm in Python mit der CAD-Bibliothek
[build123d](https://build123d.readthedocs.io/), das das 3D-Modell berechnet und als druckfertige Datei und
Vorschaubilder ausgibt. Passt im Testdruck etwas nicht, wird die Beschreibung angepasst und das Modell neu erzeugt.
Der Vorteil: Alle Masse stehen als Zahlen im Code, und wer einen anderen Adapter hat, ändert ein paar Werte und
druckt neu. Der Code ist [auf GitHub](https://github.com/max-pfeiffer/3d-models/tree/main/models/ugreen_usb_ethernet_adapter_mount)
frei verfügbar.

{{< columns count=2 >}}
{{< column >}}
{{< img src="/img/blog/ugreen-adapter-halterung.jpg" alt="Die Halterung aus transparentem, leicht glitzerndem Filament, frisch vom Drucker: ein Rahmen mit Schlitzen und vier Füssen für die Schrauben" sizes="column" >}}
{{< /column >}}
{{< column >}}
{{< img src="/img/blog/ugreen-adapter-halterung-montiert.jpg" alt="Die Halterung ist auf das schwarze Blech des Racks geschraubt, darin steckt der UGREEN-Adapter, dessen Kabel zum Raspberry Pi führt" sizes="column" >}}
{{< /column >}}
{{< /columns >}}

### Eine Box für SD-Karten

SD- und microSD-Karten sind praktisch, aber so klein, dass sie in jeder Schublade verloren gehen. Diese Box mit
Scharnierdeckel hat Platz für 11 SD-Karten und 16 microSD-Karten, jede steckt in einem eigenen Schlitz. Konstruiert
hat sie niemand von uns: Das Modell stammt von [Printables](https://www.printables.com/model/74897-sd-micro-sd-card-box-for-11-x-sd-16-x-microsd-prin),
einer Plattform, auf der Leute ihre 3D-Modelle zum Nachdrucken teilen. Herunterladen, in den Slicer laden, drucken.

![Eine dunkelviolette, aufgeklappte Box aus dem 3D-Drucker. Links elf breite Schlitze für SD-Karten, rechts zwei Reihen mit kleineren Schlitzen für microSD-Karten](/img/blog/sd-karten-box.jpg "Ordnung für SD- und microSD-Karten")

### Ein modularer Batteriehalter

Auch das zweite Modell kommt von Printables: der [Ultimate Modular Battery Holder](https://www.printables.com/model/580458-ultimate-modular-battery-holder-aaa-aa-cr2-cr14-dr/files).
Er besteht aus einzelnen Modulen für verschiedene Batteriegrössen, von AAA und AA bis zum 9-Volt-Block. Die Module
werden wie Puzzleteile ineinandergesteckt, sodass man sich genau die Kombination zusammenstellt, die man braucht.
Nichts rollt mehr herum, und man sieht auf einen Blick, wovon noch genug da ist.

![Ein neongelber Batteriehalter aus vier zusammengesteckten Modulen, darin stehen AA- und AAA-Batterien und zwei 9-Volt-Blöcke](/img/blog/batteriehalter-modular.jpg "Der modulare Batteriehalter mit Modulen für verschiedene Grössen")

## Selbst etwas bauen?

Hast du auch etwas gebaut, das in die nächste Ausgabe von *Monthly Makes* gehört? Zeig es uns an einem der offenen
Abende, dienstags und freitags ab 19:30 Uhr, oder poste es in unserem [Forum](https://discourse.starship-factory.ch/).
Und wenn du erst noch eine Werkstatt dafür brauchst: [Werde Mitglied](/mitglied-werden/).
