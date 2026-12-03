"""Dungeon-Monster aus dem Bestiarium (Physisch, Dorn, Erinnerung, Blut), Rang D bis B."""
import monster  # noqa: F401  (ANIM-Tabelle)
monster.ANIM["Bogenschuss"] = 224
monster.ANIM["Gehen"] = 21
monster.ANIM["Rennen"] = 14

H = ["Idle", "Angriff", "Treffer", "Tod"]            # Standard für Zweibeiner
G = ["Idle", "Schrei", "Angriff", "Treffer", "Tod"]  # Geister und Schreier

MONSTER = [
    # ---------------- Rang D: Physisch
    ("D", "Physisch_Gruenschleim", "green slime monster, translucent glowing green jelly blob with dissolved leather scraps and bones floating inside, dripping", "translucent green slime, bones inside", 0, [], False),
    ("D", "Physisch_Hoehlenflatterer", "cave flutterer, small ugly cave bat monster with leathery torn wings spread wide, big ears, needle teeth, pale blind eyes", "dark leathery skin, grey fur", 0, [], False),
    ("D", "Physisch_Knochenhund", "bone hound, undead dog made of yellowed bones held together by dried sinew, empty eye sockets, four legs, snarling", "yellowed bone, dried sinew", 0, [], False),
    ("D", "Physisch_Pilzling", "mushroomling, small walking mushroom creature with a big spotted brown cap, stubby root legs and arms, sleeping spores drifting from the gills", "brown spotted mushroom cap, pale stem, glowing spores", 1.0, H, True),
    ("D", "Physisch_Netzspinne", "web spider, large dark hairy dungeon spider with eight legs, many glowing red eyes, silk thread from the abdomen", "dark hairy chitin, red eyes", 0, [], False),
    ("D", "Physisch_Kistenmaul", "small chest mimic, little old wooden treasure chest with sharp teeth on the lid edges and a long tongue, tiny claws", "old wood, rusty iron bands, red tongue", 0, [], False),
    ("D", "Physisch_Leerer_Helm", "haunted empty helmet, floating old dented knight helmet with ghostly blue light glowing out of the visor slit, wisps of mist below", "dented rusty steel, ghostly blue glow", 0, [], False),
    ("D", "Physisch_Moosling", "mossling, small round stone creature covered in thick moss, looks like a mossy rock, stubby legs and arms, two tiny glowing eyes", "mossy grey stone, green moss", 0.9, H, True),
    ("D", "Physisch_Schaedelkrabbe", "skull crab, crab living inside a human skull as its shell, pincers and legs sticking out of the skull", "yellowed skull, red-brown crab shell", 0, [], False),
    ("D", "Physisch_Knochenratte", "bone rat, undead skeletal rat with patches of rotten fur, long bony tail, glowing pale eyes", "bone, rotten grey fur", 0, [], False),
    ("D", "Physisch_Fallenkaefer", "trap beetle, flat heavy armored beetle with a stone-like shell that it uses to press dungeon pressure plates", "stone grey chitin, cracks", 0, [], False),
    # ---------------- Rang D: Dorn, Erinnerung, Blut
    ("D", "Dorn_Dornenmaus", "thorn mouse, small rodent whose fur is made of black thorns, beady eyes, long thorny tail", "black thorns, brown skin", 0, [], False),
    ("D", "Dorn_Kriechdorn", "creeping thorn, wandering thorny vine creature, coiled black thorn vine that crawls like a snake, small glowing green buds", "black thorny bark, green glow", 0, [], False),
    ("D", "Erinnerung_Klagegeist", "wailing ghost, translucent pale ghost of a mourning woman in faded old dress, mouth open calling names, long drifting hair, lower body fading into mist", "pale translucent ghostly blue-white", 1.7, G, True),
    ("D", "Erinnerung_Erinnerungsfalter", "memory moth, large pale moth with wings patterned like faded old paintings and faces, glowing soft sepia dust", "pale sepia wings, glowing dust", 0, [], False),
    ("D", "Erinnerung_Spiegelwicht", "mirror imp, small thin grey imp carrying a cracked hand mirror on its back, mirror shards embedded in its skin", "grey skin, silver mirror shards", 1.0, H, True),
    ("D", "Blut_Blutzecke", "blood tick, huge swollen tick engorged with blood, glossy dark red bloated body, small head with piercing mouth, eight short legs", "glossy dark red, black legs", 0, [], False),
    ("D", "Blut_Blutfliege", "blood fly, giant bloated fly with red compound eyes, translucent veined wings, dripping blood from its proboscis", "dark red body, translucent wings", 0, [], False),
    # ---------------- Rang C: Physisch
    ("C", "Physisch_Riesenspinne", "giant spider, huge dungeon spider with paralyzing fangs dripping venom, armored black and grey legs, hairy abdomen", "black chitin, grey hair, venom", 0, [], False),
    ("C", "Physisch_Mimik", "mimic, large ornate treasure chest monster with rows of sharp teeth, huge long tongue lolling out, gold coins inside", "dark wood, gold trim, red tongue", 0, [], False),
    ("C", "Physisch_Schwebende_Klinge", "floating cursed sword, ancient longsword hovering upright with ghostly blue aura and chains around the hilt", "dark steel, ghostly blue aura", 0, [], False),
    ("C", "Physisch_Saeureschleim", "acid slime, large yellow-green acidic slime blob with half-dissolved swords and armor inside, bubbling", "translucent acid yellow-green, corroded metal", 0, [], False),
    ("C", "Physisch_Skelett_Bogenschuetze", "skeleton archer, skeleton with tattered hood and leather quiver of arrows on the back, old bone bow strapped to the back", "aged bone, rotten leather, cloth", 1.8, ["Idle", "Bogenschuss", "Treffer", "Tod"], True),
    ("C", "Physisch_Leere_Ruestung", "empty living armor, full suit of old dented plate armor with nobody inside, ghostly light glowing from the gaps and visor", "dented dark steel, ghostly glow", 1.9, ["Idle", "Schwerthieb", "Treffer", "Tod"], True),
    ("C", "Physisch_Klingenkaefer", "blade beetle, large beetle with metallic wing cases sharp as blades, opened like knives", "metallic dark blue chitin, sharp edges", 0, [], False),
    ("C", "Physisch_Saeurekaefer", "acid beetle, bulbous beetle with glowing green acid sacks on its back, dripping acid", "brown chitin, glowing green acid", 0, [], False),
    ("C", "Physisch_Sporentraeger", "spore bearer, human corpse taken over by fungus, mushrooms growing from shoulders and head, spores drifting, shambling", "pale grey skin, brown and white fungus", 1.75, ["Idle", "Schlurfen", "Angriff", "Treffer", "Tod"], True),
    # ---------------- Rang C: Dorn, Erinnerung, Blut
    ("C", "Dorn_Dornenhund", "thorn hound, lean wolf-like hound whose fur is made of black thorns, glowing green eyes, four legs, snarling", "black thorns, dark hide, green eyes", 0, [], False),
    ("C", "Dorn_Dornenkaefer", "thorn beetle, beetle with a drilling thorn horn on its head and thorny shell, made to bore through armor", "black thorny chitin, green glow", 0, [], False),
    ("C", "Erinnerung_Klageweib", "banshee, gaunt screaming ghost woman in tattered grey burial dress, long wild white hair, hollow eyes, mouth stretched in a scream", "pale grey translucent, tattered cloth", 1.8, G, True),
    ("C", "Erinnerung_Erinnerungsdieb", "memory thief, faceless hooded humanoid in a long patchwork coat made of faded memories, hands with long thin fingers, glowing sepia threads", "faded patchwork cloth, sepia glow", 1.8, H, True),
    ("C", "Erinnerung_Echo_Wanderer", "echo wanderer, translucent humanoid copy of a fallen adventurer, worn adventurer gear, flickering like an old memory, empty glowing eyes", "translucent sepia, worn leather gear", 1.8, H, True),
    ("C", "Erinnerung_Glockenwicht", "bell imp, small thin imp carrying a big old bronze bell, wearing a ragged sexton cap", "aged bronze bell, grey skin, rags", 1.0, H, True),
    ("C", "Erinnerung_Wiegengeist", "cradle ghost, sad translucent ghost of a nanny in old fashioned dress holding an empty cradle blanket, soft glow", "pale translucent blue-white, old dress", 1.6, G, True),
    ("C", "Blut_Blutfledermaus", "blood bat, large bat monster with dark red skin, swollen with blood, veined wings spread wide, fangs", "dark red skin, black veined wings", 0, [], False),
    ("C", "Blut_Blutschleim", "blood slime, large pulsing slime of dark red blood with veins and bits of bone inside, glossy", "glossy dark red blood, bone bits", 0, [], False),
    ("C", "Blut_Blutpilz", "blood fungus, cluster of fleshy dark red mushrooms growing out of a corpse's ribcage, pulsing veins", "dark red flesh fungus, bone", 0, [], False),
    # ---------------- Rang B
    ("B", "Physisch_Chimaere", "chimera, monster with lion body, goat head growing from its back and a snake as tail, four legs, scarred", "tawny fur, goat horns, green scales", 0, [], False),
    ("B", "Physisch_Knochenmagier", "bone mage, undead skeleton sorcerer in rotten dark robes, skull with glowing green eyes, bone staff with a skull, raising hands", "dark rotten robes, bone, green glow", 1.9, ["Idle", "Zauber", "Treffer", "Tod"], True),
    ("B", "Physisch_Phasenspinne", "phase spider, huge spider partly translucent and shimmering violet as if phasing between worlds, long legs", "translucent violet shimmer, dark chitin", 0, [], False),
    ("B", "Physisch_Sporenmutter", "spore mother, massive bloated fungus creature, a hill of mushrooms and fleshy fungal sacks with tendrils, clouds of spores", "pale and brown fungus, fleshy sacks", 0, [], False),
    ("B", "Dorn_Dornenbestie", "thorn beast, large bear-like beast covered in huge black thorns, glowing green eyes and sap, four legs", "black thorns, dark hide, green glow", 0, [], False),
    ("B", "Blut_Blutwolf", "blood wolf, huge wolf with dark red skinless muscles and exposed veins, glowing red eyes, four legs", "dark red raw muscle, veins", 0, [], False),
    ("B", "Erinnerung_Erinnerungsfresser", "memory eater, large floating jellyfish-like creature with long glowing sepia tendrils and faces faintly visible inside its bell", "translucent sepia, glowing tendrils", 0, [], False),
    ("B", "Erinnerung_Echo_Ritter", "echo knight, translucent knight copy of a fallen adventurer, worn plate armor flickering like an old memory, longsword", "translucent sepia steel", 1.9, ["Idle", "Schwerthieb", "Treffer", "Tod"], True),
]
