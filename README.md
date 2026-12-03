# dungeon – Velmora

Inhalte für die Dungeons des Velmora-Spiels (Unreal Engine 5). Grafik, Texturen, Dungeon-Baukasten,
Häuser und Portale liegen im Repository [grafik](https://github.com/lirakp/grafik).

## Monster (`Monster/`)

45 Dungeon-Monster aus dem Bestiarium, Rang D bis B, sortiert nach Dungeon-Art
(Physisch, Dorn, Erinnerung, Blut). Dateinamen beginnen mit der Dungeon-Art, z. B. `Blut_Blutzecke`.

![Dungeon-Monster](Monster/_Uebersicht_Dungeon_Monster.png)

| Rang | Physisch | Dorn | Erinnerung | Blut |
| --- | --- | --- | --- | --- |
| D | Grünschleim, Höhlenflatterer, Knochenhund, Pilzling, Netzspinne, Kistenmaul, Leerer Helm, Moosling, Schädelkrabbe, Knochenratte, Fallenkäfer | Dornenmaus, Kriechdorn | Klagegeist, Erinnerungsfalter, Spiegelwicht | Blutzecke, Blutfliege |
| C | Riesenspinne, Mimik, Schwebende Klinge, Säureschleim, Skelett-Bogenschütze, Leere Rüstung, Klingenkäfer, Säurekäfer, Sporenträger | Dornenhund, Dornenkäfer | Klageweib, Erinnerungsdieb, Echo-Wanderer, Glockenwicht, Wiegengeist | Blutfledermaus, Blutschleim, Blutpilz |
| B | Chimäre, Knochenmagier, Phasenspinne, Sporenmutter | Dornenbestie | Erinnerungsfresser, Echo-Ritter | Blutwolf |

**Schon vorhanden in grafik:** Skelettkrieger (D), Ghul, Skelettritter (C, Physisch), Dornranken-Wächter (C, Dorn)
und Minotaurus (B) liegen in [grafik/Monster](https://github.com/lirakp/grafik/tree/main/Monster). Sie wurden
hier nicht noch einmal abgelegt, weil sich beide Repositories den Speicher für große Dateien teilen.

### Rang A, S und SS (Bosse)

24 Bosse und Elite-Gegner, deren Lebensraum im Bestiarium ein Dungeon ist. Die Ordner sind `Rang_A`, `Rang_S`
und `Rang_SS`. Diese Modelle sind feiner aufgelöst: 70 000 Dreiecke bei A, 90 000 bei S und SS.

![Dungeon-Bosse](Monster/_Uebersicht_Dungeon_Monster_A_S_SS.png)

| Rang | Physisch | Dorn | Erinnerung | Blut |
| --- | --- | --- | --- | --- |
| A | Minotaurenfürst, Chimärenkönig, Klingenwolf, Phasenbestie, Mimikkönig, Flammenschädel, Seelenfresser | (Dornentitan in grafik) | Großes Klageweib, Erinnerungsweber, Spiegelbestie | (Blutfürst in grafik) |
| S | Schattenschleim, Seelenernter, Klingensturm | Dornenkoloss | Erinnerungsfürst, Spiegelfürst | Blutkönig |
| SS | Nachtfrostdrache, Schattenschleim-Mutter, Urschleim | Dornenwyrm | Erinnerungsschlund, Spiegelgott | Blutflut |

Mit Gerüst und Bewegungen: Großes Klageweib, Minotaurenfürst, Erinnerungsweber, Seelenfresser, Dornenkoloss,
Blutkönig, Erinnerungsfürst, Spiegelfürst, Seelenernter und Spiegelgott. Die Bosse bekommen zusätzlich
Sprungangriff, Bodenschlag oder Zauber. Drachen, Wyrm, Schleime und Kreaturen ohne Beine sind feste Modelle.
Die Beschreibungen stehen in `dungeon_monster_liste_ass.py`.

### Zwei Arten von Monstern

- **Zweibeiner mit Gerüst** (Pilzling, Moosling, Geister, Wichte, Skelett-Bogenschütze, Leere Rüstung, Sporenträger,
  Erinnerungsdieb, Echo-Wanderer, Knochenmagier, Echo-Ritter): `SK_<Name>.fbx` (Figur mit Skelett) und Bewegungen
  `A_<Name>_…fbx`: Idle, Gehen, Rennen, Treffer, Tod, dazu je nach Art Angriff, Schwerthieb, Bogenschuss, Zauber,
  Schrei oder Schlurfen. Die Bewegungsdateien enthalten nur das Skelett und sind darum klein.
- **Alle anderen** (Schleime, Spinnen, Käfer, Fledermäuse, Hunde, Truhen, schwebende Objekte): `SM_<Name>.glb`
  ohne Gerüst. Meshys automatisches Gerüst kann nur Zweibeiner. Einfache Bewegungen wie Schweben, Wabern oder
  Pulsieren gehen in Unreal über das Material oder eine Blueprint-Rotation.

### Import in Unreal

`Monster/velmora_monster_import.py` in Unreal ausführen (Edit > Plugins > Python Editor Script Plugin, dann
Tools > Execute Python Script). Es legt pro Monster Skelett-Mesh, Skelett und Animationen an, Monster ohne
Gerüst als normales Modell.

### Hinweise

- Die Geister (Klagegeist, Klageweib, Wiegengeist) und die Erinnerungswesen (Echo-Wanderer, Echo-Ritter) sind
  als feste Figuren gebaut. Durchscheinend werden sie in Unreal über ein transluzentes Material.
- Waffen fehlen bei den Zweibeinern (A-Haltung fürs Gerüst) und kommen als eigene Modelle an einen Hand-Sockel.
- `dungeon_monster_liste.py` enthält die Beschreibungen, mit denen die Monster erzeugt wurden.

## Hinweis zum Herunterladen

Die Modelle liegen in Git LFS. Zum Klonen vorher `git lfs install` ausführen.
