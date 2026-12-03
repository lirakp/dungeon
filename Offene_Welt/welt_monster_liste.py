"""Monster der offenen Welt, Rang D bis B, aus dem Bestiarium (Lebensraum außerhalb der Dungeons).
Name = <Region>_<Monster>. Format: (Rang, Name, Prompt, Texturhinweis, Höhe_m, Animationen, Gerüst?)"""
import monster  # noqa: F401
monster.ANIM.update({"Bogenschuss": 224, "Gehen": 21, "Rennen": 14})

N = ["Idle", "Angriff", "Treffer", "Tod"]          # Nahkampf
W = ["Idle", "Schwerthieb", "Treffer", "Tod"]      # mit Waffe
Z = ["Idle", "Zauber", "Treffer", "Tod"]           # Zauber
R = ["Idle", "Bodenschlag", "Treffer", "Tod"]      # Riese

MONSTER = [
    # ---------------- Rang D
    ("D", "Kaldrion_Schneegoblin", "snow goblin, small ugly green-grey goblin wrapped in shaggy dirty white furs and a fur hood, frostbitten ears, crude bone knife on its belt, hunched", "dirty white fur, grey-green skin, frost", 1.2, N, True),
    ("D", "Goblinlager_Goblin_Schamane", "goblin shaman, small hunched goblin in rags covered with feathers, bones and little pouches, wooden mask pushed up on its head, smoking bundle of herbs", "ragged brown cloth, feathers, bone, green skin", 1.2, Z, True),
    ("D", "Hohenmark_Strohwaechter", "living scarecrow, tall creepy animated scarecrow made of straw and rotten sackcloth, stitched sack head with carved face, rusty sickle hands, old torn hat", "dry straw, dirty sackcloth, rust", 1.9, N, True),
    ("D", "Eichenmark_Wurzelgnom", "root gnome, small gnarled gnome made of roots and bark, long mossy beard of roots, glowing tiny eyes, mushroom growing on its head", "dark bark, moss, roots", 0.9, N, True),
    ("D", "Staedte_Kanalratte", "sewer rat, huge mangy diseased rat the size of a dog, wet matted dark fur, yellow teeth, long scaly tail", "wet dark brown fur, pink tail", 0, [], False),
    ("D", "Eichenmark_Hauereber", "tusk boar, massive wild boar with huge curved tusks, bristly black fur, scars, small angry red eyes", "bristly black-brown fur, ivory tusks", 0, [], False),
    ("D", "Moorgrund_Moorkroete", "bog toad, large warty toad covered in toxic green slime, dark swamp mottled skin, bulging eyes", "dark green-brown warty skin, slime", 0, [], False),
    ("D", "Galgenhuegel_Aaskraehe", "carrion crow, large ragged black crow with tattered feathers, pale eyes, sharp beak stained with blood, wings half spread", "black ragged feathers", 0, [], False),
    ("D", "Nebelhain_Irrlicht", "will-o-wisp, floating ghostly orb of pale blue-green light with a faint skull-like face inside, wisps of mist trailing", "pale blue-green glow, mist", 0, [], False),

    ("D", "Rotsand_Duenenechse", "dune lizard, quadruped desert monitor lizard walking on all four legs, low horizontal body close to the ground, long whip tail, head forward, spiny frill around the neck, sand-colored scales with red stripes, animal not humanoid", "sand and red scales", 0, [], False),
    ("D", "Doerfer_Raeudenhund", "mangy rabid dog, emaciated feral dog with patchy fur, foam at the mouth, visible ribs, bared teeth", "patchy grey-brown fur, sores", 0, [], False),
    ("D", "Eichenmark_Stumpfbeisser", "stump biter, monster disguised as an old mossy tree stump with a huge hidden toothed maw, root legs", "dark rotten wood, moss, teeth", 0, [], False),
    ("D", "Felder_Kuerbisgeist", "pumpkin ghost, floating rotten carved pumpkin head with glowing orange eyes and mouth, tattered ghostly cloth and vines hanging below", "rotten orange pumpkin, glow, grey cloth", 0, [], False),
    ("D", "Rotsand_Glutskorpion", "giant ember scorpion standing tall on eight long segmented legs, body raised high off the ground, large pincers held forward, long segmented tail curled up high over its back with a big venom stinger, dark red armored carapace with glowing orange ember cracks, clear readable silhouette", "dark red carapace, orange glowing cracks", 0, [], False),
    # ---------------- Rang C
    ("C", "Grenzland_Ork_Pluenderer", "orc raider, muscular grey-green orc with tusks, mismatched looted armor pieces, fur cloak, war paint, scars", "grey-green skin, rusty armor, fur", 2.0, W, True),
    ("C", "Moorgrund_Sumpfvettel", "swamp hag, hunched old witch with long tangled hair full of moss, rotten rags, very long fingers with claws, crooked nose, swamp water dripping", "grey-green skin, moss, dark rags", 1.7, Z, True),
    ("C", "Staedte_Werratte", "wererat, humanoid rat man standing upright, ragged clothes of a city thief, long tail, sharp claws and teeth, dirty fur", "dark grey fur, brown rags", 1.8, N, True),
    ("C", "Rotsand_Sandmumie", "desert mummy, withered mummy wrapped in sand-yellow bandages, ancient gold jewelry, glowing eyes, sand pouring from its body", "yellowed bandages, dry skin, gold", 1.8, N, True),
    ("C", "Aschfeld_Aschelaeufer", "ash walker, burned undead warrior made of charred flesh and ash, still glowing ember cracks across body, remains of melted armor", "black charcoal, orange embers", 1.9, W, True),
    ("C", "Eichenmark_Schwarzbaer", "black bear, huge black bear standing on all fours, thick shaggy fur, scars, massive claws", "black shaggy fur", 0, [], False),
    ("C", "Rotsand_Riesenskorpion", "giant scorpion, enormous desert scorpion with thick armored sand-brown carapace, huge pincers, raised stinger", "sand-brown armor carapace", 0, [], False),
    ("C", "Kaldrion_Frostwolf", "frost wolf, large wolf with thick white-blue fur covered in ice crystals, icy breath, pale blue eyes", "white-blue fur, ice", 0, [], False),
    ("C", "Glutgrat_Glutwolf", "ember wolf, wolf whose fur is made of smoldering grey ash and glowing embers, burning eyes, smoke rising", "grey ash, orange embers", 0, [], False),
    ("C", "Hohenmark_Hornbulle", "giant horned bull, colossal dark bull with huge forward horns, massive muscles, steam from nostrils", "dark brown hide, horn", 0, [], False),
    ("C", "Eichenmark_Moosbaer", "moss bear, huge bear overgrown with moss, grass, ferns and small mushrooms, looks like a hill", "green moss, brown fur, ferns", 0, [], False),
    ("C", "Felder_Kokatrize", "cockatrice, monstrous rooster with a serpent tail, leathery bat wings, scaly legs, red comb, menacing", "dark feathers, green scales, red comb", 0, [], False),
    ("C", "Sturmkap_Harpyie", "harpy, monstrous half woman half bird, feathered wings for arms, bird talons for feet, wild hair, screaming face", "grey-brown feathers, pale skin", 0, [], False),
    # ---------------- Rang B
    ("B", "Waelder_Werwolf", "werewolf, huge feral wolf-man standing upright, dark shaggy fur, long claws, torn remains of human clothes, snarling", "dark grey fur, torn cloth", 2.5, N, True),
    ("B", "Kaldrion_Yeti", "yeti, huge shaggy white ape-like beast of the snow, long arms, frost in its fur, grey face with fangs", "white fur, grey skin, frost", 2.8, R, True),
    ("B", "Grenzland_Ork_Kriegsherr", "orc warlord, huge scarred orc chieftain in heavy spiked dark iron armor, skull trophies, fur mantle, tusks with gold rings", "dark iron, fur, grey-green skin, bone", 2.4, W, True),
    ("B", "Ruinen_Gespensterritter", "ghost knight, spectral knight in ancient rusted armor, translucent ghostly pale blue body visible through holes in the armor, torn cape", "rusted armor, pale blue ghost glow", 2.1, W, True),
    ("B", "Huegel_Huegelriese", "hill giant, huge crude giant with a big belly, primitive furs and leather, bald head, carrying nothing, dirty and scarred", "tan skin, brown furs and leather", 4.5, R, True),
    ("B", "Windfelder_Greif", "griffin, majestic but fierce griffin with an eagle head and wings and a lion body, brown and golden feathers", "brown and gold feathers, tawny fur", 0, [], False),
    ("B", "Rotsand_Mantikor", "manticore, monster with a lion body, a grotesque human-like face with rows of teeth, bat wings, tail of spikes", "red-brown fur, dark wings", 0, [], False),
    ("B", "Erzwall_Wyvern", "wyvern, two-legged dragon with large leathery wings, venomous stinger tail, dark grey-green scales, sharp head", "dark grey-green scales", 0, [], False),
    ("B", "Moorgrund_Sumpfhydra", "swamp hydra, huge quadruped reptile monster on four thick legs with FIVE long separate serpent necks rising from its shoulders, each neck ending in its own fanged snake head, five heads fanning out in different directions, dark swamp green scales covered in mud and algae, heavy tail", "dark green scales, mud, algae", 0, [], False),
    ("B", "Schluchtenland_Saebelzahntiger", "sabertooth tiger, huge muscular sabertooth cat with long saber fangs, sandy fur with faint stripes", "sandy fur, ivory fangs", 0, [], False),
    ("B", "Dornenreich_Hoellenhund", "hellhound, large demonic black dog with burning red cracks in its skin, fire dripping from its jaws, spiked spine", "black skin, red-orange fire", 0, [], False),
]

# Vorschau-IDs der vier Modelle ohne Textur (in Meshy mit "Refine" fertig texturieren):
# Eichenmark_Schwarzbaer   01a23d26-9916-741b-b99a-87c5287f40ff
# Kaldrion_Frostwolf       01a23d26-f12c-71e8-bd14-fddad3536318
# Glutgrat_Glutwolf        01a23d26-f5da-7224-8b3a-b9d406d74be6
# Dornenreich_Hoellenhund  01a23d2f-b61e-767a-892f-38831cbf20c1
