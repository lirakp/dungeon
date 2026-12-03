"""Dungeon-Monster Rang A bis SS (Physisch, Dorn, Erinnerung, Blut) aus dem Bestiarium."""
import monster  # noqa: F401
monster.ANIM.update({"Bogenschuss": 224, "Gehen": 21, "Rennen": 14})

B = ["Idle", "Schwerthieb", "Sprungangriff", "Treffer", "Tod"]     # Nahkampf-Boss
M = ["Idle", "Zauber", "Angriff", "Treffer", "Tod"]                 # Magier-Boss
G = ["Idle", "Schrei", "Zauber", "Treffer", "Tod"]                  # Geister-Boss
R = ["Idle", "Angriff", "Bodenschlag", "Sprungangriff", "Treffer", "Tod"]  # Riesen

MONSTER = [
    # ---------------- Rang A
    ("A", "Erinnerung_Grosses_Klageweib", "great banshee, tall terrifying ghost queen in a long tattered funeral gown and veil, flowing white hair, skeletal face, mouth open in a deadly scream, faded memories flickering in her dress", "pale ghostly white-blue, tattered grey cloth", 2.4, G, True),
    ("A", "Physisch_Minotaurenfuerst", "minotaur lord, colossal armored bull-headed warlord, huge curved horns with gold rings, heavy ornate dark iron armor, war banner on the back, scarred dark fur", "dark fur, dark iron armor, gold, horn", 3.6, R, True),
    ("A", "Physisch_Chimaerenkoenig", "chimera king, monstrous beast with a lion body and five heads growing from its shoulders: lion, goat, dragon, serpent and wolf, four legs, huge and scarred", "tawny fur, horns, green and black scales", 0, [], False),
    ("A", "Erinnerung_Erinnerungsweber", "memory weaver, tall gaunt hooded humanoid with six long thin arms weaving glowing sepia threads of memories, face hidden in shadow, loom-like frame on its back", "faded grey robe, glowing sepia threads", 2.3, M, True),
    ("A", "Physisch_Klingenwolf", "blade wolf, huge wolf whose fur is made of sharp metal blades instead of hair, glowing eyes, four legs, snarling", "steel blades, dark hide, glowing eyes", 0, [], False),
    ("A", "Physisch_Phasenbestie", "phase beast, large panther-like beast half translucent and shimmering violet as if phasing out of reality, parts of its body missing in glitches, six legs", "dark violet shimmer, black hide", 0, [], False),
    ("A", "Erinnerung_Spiegelbestie", "mirror beast, large four-legged beast whose body is covered in shards of mirror reflecting distorted faces, long neck, eyeless head", "silver mirror shards, dark skin", 0, [], False),
    ("A", "Physisch_Mimikkoenig", "mimic king, enormous treasure hoard monster, a mountain of gold coins, chests and crowns with a giant toothed maw and many tongues", "gold coins, dark wood, red tongues", 0, [], False),
    ("A", "Physisch_Flammenschaedel", "flame skull, giant floating horned skull wreathed in roaring fire, burning eyes, jaw open spitting flames", "charred bone, orange fire", 0, [], False),
    ("A", "Physisch_Seelenfresser", "soul eater, tall emaciated wraith-like humanoid in shredded black cloth, huge mouth in its chest that sucks souls, long claws, ghostly souls swirling around it", "black shredded cloth, grey skin, pale souls", 2.4, M, True),
    # ---------------- Rang S
    ("S", "Physisch_Schattenschleim", "shadow slime, large blob of pitch black glossy ooze that absorbs light, faint purple shimmer on the surface, tendrils reaching out", "pitch black glossy ooze, purple shimmer", 0, [], False),
    ("S", "Dorn_Dornenkoloss", "thorn colossus, giant humanoid guardian made of massive black thorny vines and armor-like bark plates, glowing green eyes and sap, thorn crown", "black thorny vines, bark plates, green glow", 4.5, R, True),
    ("S", "Blut_Blutkoenig", "blood king, towering regal monster on a body of congealed blood and fused bones, cape of dripping blood, crown of bloody bone spikes, veins pulsing across its body", "dark red blood, pale bone, gold", 3.0, M, True),
    ("S", "Erinnerung_Erinnerungsfuerst", "memory lord, tall noble figure in faded antique royal clothes, face a blank porcelain mask, fragments of old memories floating around him like glowing pages", "faded royal cloth, white porcelain, sepia glow", 2.4, M, True),
    ("S", "Erinnerung_Spiegelfuerst", "mirror lord, tall knight-like figure made entirely of polished mirror plates, reflections of many different warriors visible on its body, mirror sword", "polished silver mirror, dark joints", 2.4, B, True),
    ("S", "Physisch_Seelenernter", "soul reaper, towering grim reaper figure in a black hooded robe, skeletal hands, giant scythe, chains of glowing captured souls around its body", "black robe, bone, glowing pale souls", 2.8, ["Idle", "Schwerthieb", "Zauber", "Treffer", "Tod"], True),
    ("S", "Physisch_Klingensturm", "blade storm, swirling vortex of a thousand floating swords, spears and blades orbiting a glowing core", "steel blades, glowing blue core", 0, [], False),
    # ---------------- Rang SS
    ("SS", "Physisch_Nachtfrostdrache", "night frost dragon, enormous dragon of dark and ice magic, black scales covered in frost and ice crystals, glowing pale blue eyes, huge wings spread, four legs", "black scales, frost, pale blue ice", 0, [], False),
    ("SS", "Physisch_Schattenschleim_Mutter", "shadow slime mother, colossal mound of pitch black ooze with smaller slimes budding from it, giant maw, light-absorbing surface", "pitch black ooze, purple shimmer", 0, [], False),
    ("SS", "Dorn_Dornenwyrm", "thorn wyrm, gigantic serpentine dragon made of black thorny vines, coiled body, thorn spikes, glowing green maw and eyes", "black thorny vines, green glow", 0, [], False),
    ("SS", "Blut_Blutflut", "blood flood, living mass of blood and flesh, a huge pulsing heart-like body with many mouths and tendrils of blood, eyes everywhere", "dark red flesh and blood, veins", 0, [], False),
    ("SS", "Erinnerung_Erinnerungsschlund", "memory maw, enormous floating maw made of faded paintings, portraits and pages, glowing sepia vortex inside, devouring memories", "faded paintings, sepia glow", 0, [], False),
    ("SS", "Erinnerung_Spiegelgott", "mirror god, divine humanoid figure of flawless liquid mirror, halo of mirror shards, multiple faces of famous warriors reflected on its body", "liquid silver mirror, glowing halo", 3.0, B, True),
    ("SS", "Physisch_Urschleim", "primordial slime, colossal ancient slime of shifting colors, layers of every slime type swirling inside, bones of ancient creatures suspended within", "translucent shifting colors, bones", 0, [], False),
]
