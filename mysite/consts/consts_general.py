from consts.consts_autoreview import EmojiType
from consts.idleon.lava_func import lava_func
from utils.logging import get_logger
from utils.number_formatting import parse_number
from utils.text_formatting import getItemDisplayName

logger = get_logger(__name__)

# Greenstacks
greenstack_item_difficulty_groups = {
    0: {  # The timegated tier
        "Vendor Shops": [
            "CraftMat3",  # W1 Cue Tape
            "FoodPotRe2", "FoodHealth4", "Quest19",  # W2
            "FoodHealth9", "FoodHealth11", "FoodPotGr3",  #W3
            "FoodHealth12", "FoodHealth13", "FoodPotOr4", "FoodPotGr4", "FoodPotRe4", "FoodPotYe4",  #W4
            "FoodHealth14", "FoodHealth15", "OilBarrel6",  #W5
            "FoodHealth16", "FoodHealth17", "OilBarrel7",  #W6
            "FoodHealth18", "FoodHealth19",  #W7
        ],
        "Other Skilling Resources": [
            "Refinery1", "Refinery2", "Refinery3", "Refinery4", "Refinery5", "Refinery6"
        ]
    },
    1: {
        "Printable Skilling Resources": [
            "OakTree", "BirchTree", "JungleTree", "ForestTree", "ToiletTree", "PalmTree", "StumpTree", "SaharanFoal",
            "Copper", "Iron", "Gold", "Plat", "Dementia", "Void", "Lustre",
            "Fish1", "Fish2", "Fish3",
            "Bug1", "Bug2"
        ]
    },
    2: {
        "Printable Skilling Resources": [
            "Tree7", "AlienTree", "Tree8", "Tree9", "Tree11",
            "Starfire", "Marble",
            "Fish4", "Fish5", "Fish6", "Fish7",
            "Bug3", "Bug4", "Bug5", "Bug6", "Bug7", "Bug8"
        ],
        "Other Skilling Resources": [
            "CraftMat1"
        ],
        "Vendor Shops": [
            "FoodHealth14", "FoodHealth15"
        ]
    },
    3: {
        "Base Monster Materials": [
            "Grasslands1", "Grasslands2", "Grasslands4", "Grasslands3", "Jungle1", "Jungle2", "Jungle3", "Forest1", "Forest2", "Forest3"
        ],
        "Printable Skilling Resources": [
            "Tree10",
            "Dreadlo",
            "Fish8", "Fish9", "Fish10",
            "Bug9", "Bug11"
        ],
        "Other Skilling Resources": [
            "CraftMat5"
        ],
        "Vendor Shops": [
            "FoodHealth12", "FoodHealth13"
        ]
    },
    4: {
        "Base Monster Materials": [
            "Sewers1", "Sewers2", "TreeInterior1", "TreeInterior2"
        ],
        "Printable Skilling Resources": [
            "Tree12",
            "Godshard",
            "Fish11", "Fish12", "Fish13",
            'Bug10', "Bug12", "Bug13"
        ],
        "Other Skilling Resources": [
            "CraftMat6", "Soul1"
        ],
        "Vendor Shops": [
            "FoodHealth16", "FoodHealth17",
            "FoodPotOr4", "FoodPotGr4", "FoodPotRe4", "FoodPotYe4"
        ]
    },
    5: {
        "Base Monster Materials": [
            "DesertA1", "DesertA2", "DesertA3", "DesertB1", "DesertB2", "DesertB3", "DesertB4", "DesertC1", "DesertC2", "DesertC3", "DesertC4",
            "SnowA1", "SnowA2", "SnowA3"
        ],
        "Printable Skilling Resources": [
            "Tree13"
        ],
        "Other Skilling Resources": [
            "CraftMat7", "CraftMat9",
            "Critter1", "Critter2",
            "Soul2",
            "StoneHelm1",  # Helmet Upgrade Stone I
        ]
    },
    6: {
        "Base Monster Materials": [
            "SnowB1", "SnowB2", "SnowB5", "SnowB3", "SnowB4", "SnowC1", "SnowC2", "SnowC3", "SnowC4",
            "GalaxyA1", "GalaxyA2", "GalaxyA3", "GalaxyA4", "GalaxyB1", "GalaxyB2"
        ],
        "Other Skilling Resources": [
            "CraftMat8", "CraftMat10",
            "Critter3", "Critter4",
            "Soul3",
            "Quest17",  # Amarok Slab
        ]
    },
    7: {
        "Base Monster Materials": [
            "SnowA4", "SnowC5",
            "GalaxyB3", "GalaxyB4", "GalaxyB5", "GalaxyC1", "GalaxyC2", "GalaxyC3", "GalaxyC4"
        ],
        "Crystal Enemy Drops": [
            "FoodPotMana1", "FoodPotGr1", "FoodPotOr2", "Leaf1"
        ],
        "Other Skilling Resources": [
            "CraftMat11",
            "Critter5",
            "Soul4"
        ]
    },
    8: {
        "Base Monster Materials": [
            "LavaA1", "LavaA2", "LavaA3", "LavaA4", "LavaA5", "LavaB1", "LavaB2", "LavaB3", "LavaB4", "LavaB5",
            "SpiA1", "SpiA2",
        ],
        "Crystal Enemy Drops": [
            "FoodHealth6", "FoodHealth7", "FoodPotGr2", "FoodPotRe3"
        ],
        "Other Skilling Resources": [
            "CraftMat12",
            "Critter6", "Critter7",
            "Soul5"
        ]
    },
    9: {
        "Base Monster Materials": [
            "LavaB6", "LavaC1", "LavaC2",  #Can beat Kruk and move to W6 without fighting these
            "SpiA3", "SpiA4", "SpiA5", "SpiB1", "SpiB2", "SpiB3", "SpiB4", "SpiC1", "SpiC2",],
        "Crystal Enemy Drops": [
            "FoodHealth10", "FoodPotOr3", "FoodPotYe2", ],
        "Other Skilling Resources": [
            "CraftMat13", "CraftMat14",
            "Critter8", "Critter9",
            "Soul6",
            "Cutter", "TreeInterior1b",  # Bolt Cutters, Woodular Circle
        ]
    },
    10: {
        "Base Monster Materials": [
             "SpiD1", "SpiD2", "SpiD3"
        ],
        "Crystal Enemy Drops": [
            "Leaf2",
            "Leaf3",
            "FoodPotMana4", "Leaf4",
            "FoodPotYe5", "Leaf5",
            "Leaf6"
        ],
        "Other Skilling Resources": [
            "Soul7",
            "CopperBar", "IronBar", "GoldBar", "PlatBar", "DementiaBar", "VoidBar",
            "FoodMining1", "FoodFish1", "FoodCatch1", "Bullet", "BulletB"
        ],
        "Vendor Shops": [
            "OilBarrel6", "OilBarrel7"
        ]
    },
    11: {
        "Missable Quest Items": [
            "Quest3", "Quest4", "Quest7", "Quest12",
            "Quest14", "Quest22", "Quest23", "Quest24",
            "Quest32"
        ],
        "Crystal Enemy Drops": [
            "FoodPotOr1"
        ],
        "Other Skilling Resources": [
            "LustreBar", "StarfireBar", "DreadloBar", "MarbleBar", "GodshardBar",
            "Critter10", "Critter11"
        ],
        "Rare Drops": [
            'Quest78', "FoodHealth2", "FoodHealth3"
        ]
    },
    12: {
        "Missable Quest Items": [
            "GoldricP1", "GoldricP2", "GoldricP3", "Quest18", "Quest21",
        ],
        "Base Monster Materials": [
            # World 7 part 1
            'w7A1', 'w7A2', 'w7A3', 'w7A4', 'w7A5', 'w7A7', 'w7A8', 'w7A9', 'w7A10', 'w7A11', 'w7A12',
            # World 7 part 2
            'w7B1', 'w7B2', 'w7B3', 'w7B4', 'w7B5', 'w7B6', 'w7B7', 'w7B8', 'w7B9', 'w7B11', 'w7B12',
            "Sewers3"
        ],
        "Crystal Enemy Drops": [
            "EquipmentStatues7", "EquipmentStatues3", "EquipmentStatues2", "EquipmentStatues4", "EquipmentStatues14",
        ],
        "Other Skilling Resources": [
            "Peanut", "Quest68", "Bullet3", "FoodChoppin1",  #I really hate that the Slush Bucket is listed as Quest68
            "Quest13", "Spelunking0", "Spelunking1",
        ],
        "Rare Drops": [
            # World 7 part 1
            'w7A6',
            "FoodPotRe1",
            "FoodG1", "FoodG2", "FoodG3", "FoodG4", "FoodG5", "FoodG6", "FoodG7", "FoodG8", "FoodG10", "FoodG13", "FoodG14",  # Gold Foods
            "FoodG11", "FoodG12",  # Golden Nigiri, Golden Dumpling
        ],
        "Boss Drop": [
            "Meatloaf", "Quest29",  # Magic Meatloaf, Chaotic Amarok Slab
            "JobApplication",  # Dr. Defecaus
            "Quest41",  # Flowies - Baba Yaga, same drops per kill as Job Application, Colosseum makes it easier
        ],
    },
    13: {
        "Base Monster Materials": [
            "Quest15", "Hgg", "Line9",  # Zeus Gon Fishin
        ],
        "Crystal Enemy Drops": [
            "EquipmentStatues1", "EquipmentStatues5",  #Power and Health statues are still more common than W2 statues
            "EquipmentStatues10", "EquipmentStatues12", "EquipmentStatues13", "EquipmentStatues8", "EquipmentStatues11",  #W2 statues
            "EquipmentStatues18",  #W3 EhExPee statue
            "EquipmentStatues20", "EquipmentStatues21", "EquipmentStatues22",  # W4 Statues
            "rtt0",
            "StoneA1", "StoneW1", "StoneZ1", "StoneT1",
            "StoneZ2", "StoneT2",
            "PureWater",
            "FoodG9"
        ],
        "Other Skilling Resources": [
            "EquipmentSmithingTabs2",
            'EquipmentSmithingTabs3',
            "PeanutG",
            "Spelunking2",
            "Soul8",  # Deepsea Soul
            "Tree14", "Bug15",  # Seaweed Logs, Litterbug
        ],
        "Rare Drops": [
            "FoodPotMana3", "ButterBar", "EquipmentStatues9", "OilBarrel2", "FoodPotRe2", "FoodPotGr3", "FoodHealth9",
            'EquipmentStatues29',  # Villager Statues from Caverns
            'EquipmentStatues26', 'EquipmentStatues27', 'EquipmentStatues28', 'EquipmentStatues31', 'EquipmentStatues32',  # Compost, Stealth, Essence, Spelunky, Reef Coral Statues
            "EfauntDrop2", "Chiz0", "Chiz1", "TrollPart", "KrukPart2",  # Ribbed Tunic, Chizoar Spike/Stalagmite, Troll Scales, Kruk Cavity Tooth
            "MidnightCookie", "PetEgg", "SpiA2b", "SpiB2b",  # Midnight Cookie, Pet Egg, Stacked Rice Cake, Dark Lantern
            "Quest95",  # Birthday Candle
        ]
    },
    14: {
        "Crystal Enemy Drops": [
            "StoneW2", 'ResetFrag', "SilverPen",
            "EquipmentStatues23", "EquipmentStatues24", "EquipmentStatues25",  # W5 Statues
            "StoneA2b", "StoneZ3", "StoneZ4",  # Armor Upgrade Stone B, Mystery Upgrade Stone III/IV
        ],
        "Other Skilling Resources": [
            "FoodTrapping1", "FoodWorship1",
            "Ladle",
            "ResetCompletedS",  # Talent Point / Star Talent Reset Potions
            "PrehistriumBar",  # Prehistrium Bar
            "Prehistrium",  # Prehistrium Ore
        ],
        "Rare Drops": [
            'Sewers1b',  #W1 Golden Plop
            'DesertC2b', 'DesertA3b',  #W2 Ghost and Nuget Cake
            'SnowC4a', 'SnowB2a',  #W3 Black Lense and Ice Age 3
            'EfauntDrop1',
            'EquipmentStatues15',  #Bullseye
            'EquipmentStatues16', 'EquipmentStatues17', 'EquipmentStatues19',  # W3 Statues
            'EquipmentStatues30',  # Dragon Warrior Statues from Caverns
            "BabaYagaETC",  # Baba Yaga Baby Eggs
            "Key1", "Key2", "Key3", "Key4",  # Forest Villa, Efaunt's Tomb, Chizoar's Cavern, Troll's Enclave Keys
        ]
    },
    15: {
        "Other Skilling Resources": [
            "Critter1A", "Critter2A", "Critter3A", "Critter4A", "Critter5A",
            "Critter6A", "Critter7A", "Critter8A", "Critter9A", "Critter10A",
            "Critter11A",
            "Spelunking3",
            "Refinery7", "Refinery8",  # Crosslink Salt, Propagated Salt
            # World 7 part 2
            'Spelunking4', 'Spelunking5', 'Spelunking6',
            'Line13',
            "Gfoodcoupon",  # Gold Food Coupon
            # Sparkie..Evermere Ore and Bar
            "Ore1", "Ore2", "Ore3", "Ore4", "Ore5", "Ore6", "Ore7", "Ore8",
            "Ore1Bar", "Ore2Bar", "Ore3Bar", "Ore4Bar",
            "Ore5Bar", "Ore6Bar", "Ore7Bar", "Ore8Bar",
        ],
        'Rare Drops': [
            'StoneA2',  #W1 Armor Upgrade Stone II
            'DesertA1b',  #W2 Glass Shard
            'SnowA2a',  #W3 Yellow Snowflake
            'GalaxyC1b', 'GalaxyA2b',  #W4 Pearler Shell + Lost Batteries
            # W4
            'Line3', 'Line8', 'Line12',
            'Weight3', 'Weight4', 'Weight7', 'Weight13',
            # W5
            'LavaA1b', 'LavaA5b', 'LavaB3b', 'Key5', 'Line4', 'Weight9',
            # W6
            'Line14',  # Its Alright Celebration, Samurai Guardian only
            # World 7 part 1
            'Coral1', 'Coral2', 'Coral3',
            # World 7 part 2
            'Coral4', 'w7B1b',
            'Coral5', 'Coral6', 'w7B11b', 'w7B12b',
            'Quest110',  # Zenith Cluster
        ],
        'Boss Drop': [
            # Every day boss gem farm
            'KrukPart', 'StoneA6', 'StoneW7', 'StoneT6', 'StoneHelm7',
            'ExpBalloon1',  # Small Experience Balloon
            'StoneA3b',
        ],
        "Base Monster Materials": [
            "w7B10",  # Magmaspike, 1e-8 drop chance
        ],
        "Colosseum": [
            "StoneA3", "StoneW3",  # Armor/Weapon Upgrade Stone III
        ],
    },
    16: {  # Technically obtainable, but very unrealistic to farm - Tier 15 is already at capacity
        "Base Monster Materials": [
            'StoneT1eb', 'StoneAeB', 'StoneWeb',  # Summer Tool/Armor/Weapon Upgrade Stones - event gated
            'StoneTempestB0', 'StoneTempestB1', 'StoneTempestB2', 'StoneTempestR0', 'StoneTempestR1', 'StoneTempestR2',  # Tempest Bow/Ring Stones
            "FoodEvent5", "FoodEvent6", "FoodEvent7", "FoodEvent8",  # Cherry, Lemony, Minto, Milk Choco
            "ResetCompleted",
        ],
        "Boss Drop": [
            "EmpPart",  # Emperor Ribbon - capped by daily Emperor showdown attempts
        ],
        "Other Skilling Resources": [
            # Molt..Behemoure Ore and Bar
            "Ore9", "Ore10", "Ore11", "Ore12", "Ore13", "Ore14",
            "Ore9Bar", "Ore10Bar", "Ore11Bar", "Ore12Bar", "Ore13Bar", "Ore14Bar",
        ],
        "Colosseum": [
            "StoneA4", "StoneW4",  # Armor/Weapon Upgrade Stone IV
            "StoneA5", "StoneW5",  # Armor/Weapon Upgrade Stone V
        ],
    }
}
missable_gstacks_dict = {
    #  ItemName               Codename     Quest Codeame          Quest Name                                          Wiki link to the item                             Recommended Class/Farming notes
    "Dog Bone":              ["Quest12",   "Dog_Bone1",           "Dog Bone: Why he Die???",                          "https://idleon.wiki/wiki/Dog_Bone",              "Active ES or time candy.", 'dog-bone-npc'],
    "Ketchup Bottle":        ["Quest3",    "Picnic_Stowaway2",    "Picnic Stowaway: Beating Up Frogs for some Sauce", "https://idleon.wiki/wiki/Ketchup_Bottle",        "Active ES or time candy.", 'picnic-stowaway'],
    "Mustard Bottle":        ["Quest4",    "Picnic_Stowaway2",    "Picnic Stowaway: Beating Up Frogs for some Sauce", "https://idleon.wiki/wiki/Mustard_Bottle",        "Active ES or time candy.", 'picnic-stowaway'],
    "Strange Rock":          ["Quest7",    "Stiltzcho2",          "Stiltzcho: No Stone Unturned",                     "https://idleon.wiki/wiki/Strange_Rock",          "Active ES or time candy.", 'stiltzcho'],
    "Loomi's Room Key":      ["Quest18",   "Loominadi1",          "Loominadi: Rhyming is Key!",                       "https://idleon.wiki/wiki/Loomi's_Room_Key",      "Active ES or time candy.", 'loominadi'],
    "Time Thingy":           ["Quest21",   "Funguy3",             "Funguy: Partycrastination",                        "https://idleon.wiki/wiki/Time_Thingy",           "Active ES or time candy.", 'funguy'],
    "Employment Statistics": ["Quest14",   "TP_Pete2",            "TP Pete: The Rats are to Blame!",                  "https://idleon.wiki/wiki/Employment_Statistics", "Active ES or time candy.", 'tp-pete'],
    "Corporatube Sub":       ["Quest22",   "Mutton4",             "Mutton: 7 Figure Followers",                       "https://idleon.wiki/wiki/Corporatube_Sub",       "Active ES or time candy.", 'mutton'],
    "Instablab Follower":    ["Quest23",   "Mutton4",             "Mutton: 7 Figure Followers",                       "https://idleon.wiki/wiki/Instablab_Follower",    "Active ES or time candy.", 'mutton'],
    "Cloudsound Follower":   ["Quest24",   "Mutton4",             "Mutton: 7 Figure Followers",                       "https://idleon.wiki/wiki/Cloudsound_Follower",   "Active ES or time candy.", 'mutton'],
    "Casual Confidante":     ["GoldricP1", "Goldric3",            "Goldric: Only Winners have Portraits",             "https://idleon.wiki/wiki/Casual_Confidante",     "Active ES or time candy.", 'goldric'],
    "Triumphant Treason":    ["GoldricP2", "Goldric3",            "Goldric: Only Winners have Portraits",             "https://idleon.wiki/wiki/Triumphant_Treason",    "Active ES or time candy.", 'goldric'],
    "Claiming Cashe":        ["GoldricP3", "Goldric3",            "Goldric: Only Winners have Portraits",             "https://idleon.wiki/wiki/Claiming_Cashe",        "Active ES or time candy.", 'goldric'],
    "Monster Rating":        ["Quest32",   "XxX_Cattleprod_XxX3", "XxX_Cattleprod_XxX: Ok, NOW it's Peak Gaming!",    "https://idleon.wiki/wiki/Monster_Rating",        "Monster Ratings can drop from Crystal enemies, making Divine Knight the better farmer for Monster Ratings.", 'xxx-cattleprod-xxx']
}
expected_stackables = {
    'Missable Quest Items': [
        'Quest3', 'Quest4', 'Quest7', 'Quest12', 'Quest18', 'Quest21', 'Quest14',
        'Quest22', 'Quest23', 'Quest24', 'GoldricP1', 'GoldricP2', 'GoldricP3',
        'Quest32',
    ],
    'Base Monster Materials': [
        'Grasslands1', 'Grasslands2', 'Grasslands4', 'Grasslands3', 'Jungle1', 'Jungle2', 'Jungle3', 'Forest1', 'Forest2', 'Forest3', 'Sewers1',
        'Sewers2', 'TreeInterior1', 'TreeInterior2',  # W1
        'DesertA1', 'DesertA2', 'DesertA3', 'DesertB1', 'DesertB2', 'DesertB3', 'DesertB4', 'DesertC1', 'DesertC2', 'DesertC3', 'DesertC4',  # W2
        'SnowA1', 'SnowA2', 'SnowA3', 'SnowB1', 'SnowB2', 'SnowB5', 'SnowB3', 'SnowB4', 'SnowC1', 'SnowC2', 'SnowC3', 'SnowC4', 'SnowA4', 'SnowC5',  # W3
        'GalaxyA1', 'GalaxyA2', 'GalaxyA3', 'GalaxyA4', 'GalaxyB1', 'GalaxyB2', 'GalaxyB3', 'GalaxyB4', 'GalaxyB5', 'GalaxyC1', 'GalaxyC2',
        'GalaxyC3', 'GalaxyC4',  # W4
        'LavaA1', 'LavaA2', 'LavaA3', 'LavaA4', 'LavaA5', 'LavaB1', 'LavaB2', 'LavaB3', 'LavaB4', 'LavaB5', 'LavaB6', 'LavaC1', 'LavaC2',  # W5
        'SpiA1', 'SpiA2', 'SpiA3', 'SpiA4', 'SpiA5', 'SpiB1', 'SpiB2', 'SpiB3', 'SpiB4', 'SpiC1', 'SpiC2', 'SpiD1', 'SpiD2', 'SpiD3',  # W6
        'w7A1', 'w7A2', 'w7A3', 'w7A4', 'w7A5', 'w7A7', 'w7A8', 'w7A9', 'w7A10', 'w7A11', 'w7A12',
        # World 7 part 2
        'w7B1', 'w7B2', 'w7B3', 'w7B4', 'w7B5', 'w7B6', 'w7B7', 'w7B8', 'w7B9', 'w7B10', 'w7B11', 'w7B12',
        'Sewers3', 'Quest15', 'Hgg',  # Specialty Monster Materials
        'Gfoodcoupon', 'Line9',
        'StoneT1eb', 'StoneAeB', 'StoneWeb',
        'StoneTempestB0', 'StoneTempestB1', 'StoneTempestB2', 'StoneTempestR0', 'StoneTempestR1', 'StoneTempestR2',
    ],
    'Crystal Enemy Drops': [
        'SilverPen', 'ResetFrag',
        'FoodPotMana1', 'FoodPotGr1', 'FoodPotOr1', 'FoodPotOr2', 'Leaf1',  # W1
        'FoodHealth6', 'FoodHealth7', 'FoodPotGr2', 'FoodPotRe3', 'Leaf2', 'StoneA2b',  # W2
        'FoodHealth10', 'FoodPotOr3', 'FoodPotYe2', 'Leaf3',  # W3
        'FoodPotMana4', 'Leaf4',  # W4
        'FoodPotYe5', 'Leaf5',  # W5
        'Leaf6', 'StoneZ4',  # W6
        'EquipmentStatues7', 'EquipmentStatues3', 'EquipmentStatues2', 'EquipmentStatues4', 'EquipmentStatues14',  # 'W1' statues, some in W1-W3
        'EquipmentStatues1', 'EquipmentStatues5',
        'EquipmentStatues10', 'EquipmentStatues12', 'EquipmentStatues13', 'EquipmentStatues8', 'EquipmentStatues11',  # W2 statues are all slower than Power/Health
        'rtt0', 'StoneZ1', 'StoneT1', 'StoneW1', 'StoneA1', 'StoneHelm1',  #W1 Slow drops = Town TP + Stones
        'StoneT2', 'StoneZ2',  'StoneW2', 'StoneA2',  # W2 upgrade stones and Mystery2
        'PureWater', 'EquipmentStatues18',  #W3 Slow drops = Distilled Water + EhExPee Statue
        'EquipmentStatues20', 'EquipmentStatues21', 'EquipmentStatues22',  # W4 Statues
        'EquipmentStatues23', 'EquipmentStatues24', 'EquipmentStatues25', 'FoodG9', 'StoneZ3',  #W5 Slow drops = Golden W5 Sammy + Statues
    ],
    'Printable Skilling Resources': [
        'OakTree', 'BirchTree', 'JungleTree', 'ForestTree', 'ToiletTree', 'PalmTree', 'StumpTree', 'SaharanFoal',  # Logs1
        'Tree7', 'AlienTree', 'Tree8', 'Tree9', 'Tree11', 'Tree10', 'Tree12', 'Tree13', 'Tree14',  # Logs2

        'Copper', 'Iron', 'Gold', 'Plat', 'Dementia', 'Void', 'Lustre',  # Ores1
        'Starfire', 'Marble', 'Dreadlo', 'Godshard', 'Prehistrium',  # Ores2
        "Ore1", "Ore2", "Ore3", "Ore4", "Ore5", "Ore6", "Ore7",
        "Ore8", "Ore9", "Ore10", "Ore11", "Ore12", "Ore13", "Ore14",

        'Fish1', 'Fish2', 'Fish3', 'Fish4',  # Small Fish
        'Fish5', 'Fish6', 'Fish7', 'Fish8',  # Medium Fish
        'Fish9', 'Fish10', 'Fish11', 'Fish13', 'Fish12',  # Large Fish

        'Bug1', 'Bug2', 'Bug3', 'Bug4',  # W2 Bugs
        'Bug5', 'Bug6', 'Bug7', 'Bug8',  # W3-4 Bugs
        'Bug9', 'Bug11', 'Bug10', 'Bug12', 'Bug13',  # W5-6 Bugs
        'Bug15',  # W7 bugs
    ],
    'Other Skilling Resources': [
        'CraftMat1', 'CraftMat5', 'CraftMat6', 'CraftMat7', 'CraftMat8', 'CraftMat9', 'CraftMat10', 'CraftMat11', 'CraftMat12', 'CraftMat13',  #Anvil1
        'CraftMat14',
        'Critter1', 'Critter2', 'Critter3', 'Critter4', 'Critter5', 'Critter6',  #Critter1
        'Critter7', 'Critter8', 'Critter9', 'Critter10', 'Critter11',
        'Critter1A', 'Critter2A',  'Critter3A', 'Critter4A', 'Critter5A', 'Critter6A', 'Critter7A', 'Critter8A',  #ShinyCritter1
        'Critter9A', 'Critter10A', 'Critter11A',  #ShinyCritter2
        'Soul1', 'Soul2', 'Soul3', 'Soul4', 'Soul5', 'Soul6', 'Soul7', 'Soul8',  #WorshipSouls
        'CopperBar', 'IronBar', 'GoldBar', 'PlatBar', 'DementiaBar', 'VoidBar', 'LustreBar',  #SmeltedBars1
        'StarfireBar', 'DreadloBar', 'MarbleBar', 'GodshardBar', 'PrehistriumBar',  #SmeltedBars2
        "Ore1Bar", "Ore2Bar", "Ore3Bar", "Ore4Bar", "Ore5Bar", "Ore6Bar", "Ore7Bar",
        "Ore8Bar", "Ore9Bar", "Ore10Bar", "Ore11Bar",
        "Ore12Bar", "Ore13Bar", "Ore14Bar",
        'Bullet', 'BulletB', 'FoodMining1', 'FoodFish1', 'FoodCatch1', 'Peanut',  #Crafted1
        'Quest68', 'Bullet3', 'FoodChoppin1', 'EquipmentSmithingTabs2', 'EquipmentSmithingTabs3',  #Crafted2
        'Quest13',
        'PeanutG',  #Gold Peanut Crafted
        'FoodTrapping1', 'FoodWorship1',  # Critter Numnums and Soulble Gum Crafted
        'Refinery1', 'Refinery2', 'Refinery3', 'Refinery4', 'Refinery5', 'Refinery6',
        'Refinery7', 'Refinery8',
        'Ladle',
        'Spelunking0', 'Spelunking1', 'Spelunking2', 'Spelunking3',
        # World 7 part 2
        'Spelunking4', 'Spelunking5', 'Spelunking6',
        'Line13',
        'ResetCompleted', 'ResetCompletedS',
    ],
    'Vendor Shops': [
        'FoodHealth18', 'FoodHealth19', 'FoodHealth14', 'FoodHealth15', 'FoodHealth16', 'FoodHealth17',
        'FoodHealth12', 'FoodHealth13', 'FoodPotOr4', 'FoodPotGr4', 'FoodPotRe4',
        'FoodPotYe4', 'OilBarrel6', 'OilBarrel7', 'FoodHealth4', 'FoodHealth9', 'FoodHealth11', 'Quest19', 'CraftMat3',  # Sorted by daily quantity
        'FoodPotGr3',  #Decent Speed from W3 Shop + Sir Stache
        'FoodPotRe2',  #Average Life Potion from W2 Shop + Gigafrogs
    ],
    'Rare Drops': [
        'FoodHealth2', 'FoodHealth3',
        # TODO: Move Statues to their corresponding Crystals
        'EquipmentStatues9', 'EquipmentStatues15', 'EquipmentStatues16', 'EquipmentStatues17', 'EquipmentStatues19',
        'EquipmentStatues26', 'EquipmentStatues27', 'EquipmentStatues28', 'EquipmentStatues29', 'EquipmentStatues30',
        'EquipmentStatues31', 'EquipmentStatues32',
        'Cutter', 'OilBarrel2', 'Sewers1b', 'TreeInterior1b', 'FoodPotRe2', 'FoodPotRe1', 'Key1',  # W1 Rare Drops
        'DesertC2b', 'DesertA3b', 'DesertA1b', 'MidnightCookie', 'Key2',  # W2 Rare Drops
        'Quest78', 'SnowC4a', 'SnowB2a', 'SnowA2a', 'FoodHealth9', 'FoodPotMana3', 'FoodPotGr3', 'Key3',  # W3 Rare Drops
        # W4
        'GalaxyC1b', 'GalaxyA2b', 'Key4', 'PetEgg',
        'Line3', 'Line8', 'Line12',
        'Weight3', 'Weight4', 'Weight7', 'Weight13',
        # W5
        'LavaA1b', 'LavaA5b', 'LavaB3b', 'Key5', 'Line4', 'Weight9',
        'EfauntDrop1', 'EfauntDrop2', 'Chiz0', 'Chiz1', 'TrollPart', 'KrukPart2',  # Basic Efaunt material
        'SpiA2b', 'SpiB2b', 'Quest95',  #W6 Rare Drops
        'FoodG1', 'FoodG2', 'FoodG3', 'FoodG4', 'FoodG5', 'FoodG6', 'FoodG7', 'FoodG8', 'FoodG10',  # Gold Foods
        'FoodG11', 'FoodG12', 'FoodG13', 'FoodG14', 'ButterBar',  # Gold Foods
        'Line14',  # W6
        # World 7 part 1
        'Coral1', 'Coral2', 'Coral3', 'w7A6',
        # World 7 part 2
        'Coral4', 'w7B1b', 'Quest110',
        'Coral5', 'Coral6', 'w7B11b', 'w7B12b',
        'FoodEvent5', 'FoodEvent6', 'FoodEvent7', 'FoodEvent8',
    ],
    'Boss Drop': [
        'BabaYagaETC',
        'ExpBalloon1',
        'Meatloaf', 'Quest17', 'Quest29', 'JobApplication',
        'KrukPart', 'StoneA6', 'StoneW7', 'StoneT6', 'StoneHelm7',
        'Quest41',
        'StoneA3b',
        'EmpPart',  # Emperor Ribbon, W6 boss material
    ],
    "Colosseum": [
        # Armor/Weapon Upgrade Stone III/IV/V, only from chests
        "StoneA3", "StoneW3", "StoneA4", "StoneW4", "StoneA5", "StoneW5",
    ],
    'Cheater': [
        'CraftMat2',  # Crimson String
        'OilBarrel1', 'OilBarrel3', 'OilBarrel4', 'OilBarrel5',  # Oil Barrels
        'PureWater2',  # Alchemy Dense water
        'Quest1', 'Quest2', 'Quest5', 'Quest6', 'Quest8', 'Quest10', 'Quest11', 'Quest16', 'Quest20', 'Quest25',
        'Quest26', 'Quest27', 'Quest28', 'Quest30', 'Quest31', 'Quest33', 'Quest34', 'Quest36', 'Quest37', 'Quest38', 'Quest39', 'Quest40',
        'Quest42', 'Quest43', 'Quest44', 'Quest45', 'Quest46', 'Quest47', 'Quest48', 'Quest49', 'Quest50', 'Quest9',
        'Mayo', 'Trash', 'Trash2', 'Trash3',  # Treasure Hunt rewards
        'FoodHealth5',  #Small quantity foods
        'BobJoePickle', 'BallJoePickle', 'BoneJoePickle',  #Pickles
        'FoodPotYe1', 'FoodPotYe3',  # EXP 1 and 3
        'FoodEvent1', 'FoodEvent2', 'FoodEvent3', 'FoodEvent4',  # Event Foods
        'Pearl1', 'Pearl2', 'Pearl3', 'Pearl4', 'Pearl5', 'Pearl6',  # Skilling Speed Pearls, EXP pearls
        'Line1', 'Line2', 'Line5', 'Line6', 'Line7', 'Line10', 'Line11',  # Fishing Lines
        'ExpBalloon2', 'ExpBalloon3',  # Experience Balloons
        'Timecandy1', 'Timecandy2', 'Timecandy3', 'Timecandy4', 'Timecandy5', 'Timecandy6', 'Timecandy7', 'Timecandy8', 'Timecandy9',  # Time Candies
        'Whetstone', 'Quest72', 'Quest73', 'Quest76', 'Quest77',  # Other Time Skips
        'Quest70', 'Quest71', 'Quest75', 'ItemsCoupon1', 'ItemsCoupon2',  # Loot Bags
        'FoodHealth8', 'Quest69', 'Quest74',  # Unobtainables
        'EquipmentStatues6',  # Kachow
        'ClassSwap', 'ClassSwapB', 'ResetBox',
        'FoodG15',
    ],
    'Legacy': [  # Previously legitimately obtainable, since removed from the game - not achievable by new players
        'FoodPotMana2',  # Average Mana Potion
        'FoodHealth1',  # Nomwich - W1 shop stock is too small to greenstack in reasonable time
    ]
}
greenstack_amount = 10 ** 7
# Categories excluded from the "expected" (achievable-by-new-players) greenstack count
excluded_gstack_categories = ('Cheater', 'Legacy')
gstackable_codenames = [item for items in expected_stackables.values() for item in items]
gstackable_codenames_expected = [
    item for category, items in expected_stackables.items() if category not in excluded_gstack_categories for item in items
]
# Legitimately obtainable codenames (everything except 'Cheater'), regardless of whether they're
# still achievable by new players - used to keep Legacy items out of the "unprecedented" gstack list
gstack_unique_known = {
    item for category, items in expected_stackables.items() if category != 'Cheater' for item in items
}
gstacks_rated_items = []
quest_items_codenames = expected_stackables["Missable Quest Items"]
for dg in greenstack_item_difficulty_groups:
    for category in greenstack_item_difficulty_groups[dg]:
        for item_name in greenstack_item_difficulty_groups[dg][category]:
            gstacks_rated_items.append(item_name)
gstack_rated_not_expected = [item for item in gstacks_rated_items if item not in gstackable_codenames_expected]
if len(gstack_rated_not_expected) > 0:
    logger.warning(f"{len(gstack_rated_not_expected)} Rated but not Expected Greenstacks found: {gstack_rated_not_expected}")
gstack_expected_not_rated = {item:getItemDisplayName(item) for item in gstackable_codenames_expected if item not in gstacks_rated_items}
gstack_unique_expected = set()
gstack_duplicate_expected = set()
for item_name in gstackable_codenames_expected:
    if item_name in gstack_unique_expected:
        gstack_duplicate_expected.add(item_name)
    else:
        gstack_unique_expected.add(item_name)
# Expected: sold in Vendor Shops + also a Rare Drop from enemies
gstack_duplicate_expected -= {'FoodPotGr3', 'FoodPotRe2', 'FoodHealth9'}
if len(gstack_duplicate_expected) > 0:
    logger.warning(f"{len(gstack_duplicate_expected)} Duplicate entries in GStack Expected list: {gstack_duplicate_expected}")

#Cards
max_card_stars = 6
key_cards = 'Cards0'
cards_max_level = 7
star_tiers = ['Unlock', 'Bronze', 'Silver', 'Gold', 'Platinum', 'Ruby', 'Majestic']

# `CardSets = function` in source. Last updated in v2.564
#Please note: `IDforCardSETbonus` has the same set bonus info, but is in a different order than CardStuff. Don't use that.
CardSets = ["{%_EXP_if_below_Lv_50 8 CardSet0.png".split(" "), "{%_All_Food_Effect 10 CardSet1.png".split(" "), "{%_Skill_Efficiency 8 CardSet2.png".split(" "), "{%_Skill_EXP_Gain 5 CardSet3.png".split(" "), "{%_DEF_and_ACC 5 CardSet4.png".split(" "), "{%_Skill_AFK_Gain_Rate 2 CardSet5.png".split(" "), "{%_Crit_Chance 6 CardSet6.png".split(" "), "{%_Fight_AFK_Gain_Rate 2 CardSet8.png".split(" "), "{%_Multikill_Per_Tier 6 CardSet9.png".split(" "), "{%_Class_Exp_(Multi) 10 CardSet10.png".split(" "), "{%_Skill_Exp_(Multi) 25 CardSet11.png".split(" "), "{%_more_Dungeon_Credits 5 CardSet7.png".split(" "), "{%_Dmg,_Drop,_and_EXP 6 CardSet26.png".split(" "), "{%_Drop_Rate 7 CardSet25.png".split(" "), "_ 7 Blank.png".split(" ")]
cardset_identifiers = [set_details[0] for set_details in CardSets]

cardset_names = [
    "Blunder Hills",
    "Yum-Yum Desert",
    "Easy Resources",
    "Medium Resources",
    "Frostbite Tundra",
    "Hard Resources",
    "Hyperion Nebula",
    "Smolderin' Plateau",
    "Spirited Valley",
    "Shimmerfin Deep",
    "Extreme Resources",
    "Dungeons",
    "Bosses n Nightmares",
    "Events",
]

# `CardStuff = function` in source. Last updated in v2.564
card_raw_data = [
    [
        ["mushG", "A0", "5", "+{_Base_HP", "12"],
        ["mushR", "A1", "10", "+{_Base_LUK", "3"],
        ["frogG", "A2", "6", "+{_Base_MP", "10"],
        ["beanG", "A3", "7", "+{_Base_Damage", "7"],
        ["slimeG", "A4", "8", "+{_Base_WIS", "2"],
        ["snakeG", "A5", "9", "+{_Move_Spd", "1"],
        ["carrotO", "A6", "10", "+{_Base_AGI", "2"],
        ["goblinG", "A7", "10", "+{%_Total_HP", "2"],
        ["plank", "A8", "10", "+{_Base_STR", "2"],
        ["frogBIG", "A9", "10", "+{%_Card_Drop_Chance", "5"],
        ["poopSmall", "A10", "10", "+{%_Crystal_Mob_Spawn_Chance", "10", ],
        ["ratB", "A11", "10", "+{%_Critical_Chance", "1"],
        ["branch", "A12", "10", "+{_Base_WIS", "5"],
        ["acorn", "A13", "10", "+{%_Money_from_Monsters", "5"],
        ["Crystal0", "A14", "3", "+{%_Total_Drop_Rate", "5"],
        ["mushW", "A16", "10", "+{%_Total_Accuracy", "5"],
    ],
    [
        ["jarSand", "B1", "10", "+{%_EXP_Conversion_from_Talent", "12", ],
        ["mimicA", "B2", "10", "+{%_Total_Drop_Rate", "2"],
        ["crabcake", "B3", "10", "+{%_To_not_consume_Food", "5"],
        ["coconut", "B4", "10", "+{_Base_AGI", "5"],
        ["sandcastle", "B5", "10", "+{%_Total_Accuracy", "4"],
        ["pincermin", "B6", "10", "+{_Weapon_Power", "1"],
        ["potato", "B7", "10", "+{%_Critical_Damage", "3"],
        ["steak", "B8", "10", "+{_Base_STR", "5"],
        ["moonman", "B9", "10", "+{%_Monster_EXP_While_Active", "8"],
        ["sandgiant", "B10", "10", "+{%_Minimum_Damage", "2"],
        ["snailZ", "B11", "10", "+{%_Card_Drop_Chance", "8"],
        ["shovelR", "B12", "10", "+{_Base_LUK", "6"],
        ["Crystal1", "B13", "3", "+{%_EXP_from_monsters", "2"],
        ["Bandit_Bob", "B14", "1", "+{%_Money_from_Monsters", "1"],
        ["Blank", "A0", "10", "+{%", "3"],
        ["Blank", "A0", "10", "+{%", "3"],
    ],
    [
        ["Copper", "C1", "10", "+{_Base_accuracy", "4"],
        ["Iron", "C2", "10", "+{%_Total_Mining_Efficiency", "5"],
        ["Gold", "C3", "10", "+{%_Mining_EXP", "5"],
        ["ForgeA", "C16", "10", "+{%_Smithing_EXP_(Passive)", "4"],
        ["OakTree", "C4", "10", "+{_Base_Defence", "3"],
        ["BirchTree", "C5", "10", "+{%_Total_Choppin_Efficiency", "5", ],
        ["JungleTree", "C6", "10", "+{%_Choppin_EXP", "5"],
        ["ForestTree", "C7", "10", "+{%_EXP_Conversion_from_Talent", "8", ],
        ["Fish1", "C8", "10", "+{%_Total_MP", "3"],
        ["Fish2", "C9", "10", "+{%_Total_Fishing_Efficiency", "5"],
        ["Fish3", "C10", "10", "+{%_Fishing_EXP", "5"],
        ["Bug1", "C11", "10", "+{%_Monster_EXP_While_Active", "4"],
        ["Bug2", "C12", "10", "+{%_Total_Catching_Efficiency", "5"],
        ["Blank", "A0", "10", "+{%", "3"],
        ["Blank", "A0", "10", "+{%", "3"],
        ["Blank", "A0", "10", "+{%", "3"],
    ],
    [
        ["Plat", "D2", "10", "+{%_Mining_Away_Gains", "2"],
        ["Dementia", "D1", "10", "+{%_Mining_Speed", "4"],
        ["Void", "D3", "10", "+{%_Total_Mining_Efficiency", "6"],
        ["Lustre", "D4", "10", "+{%_Mining_Speed", "5"],
        ["ForgeB", "D16", "10", "+{%_Smithing_EXP_(Passive)", "7"],
        ["PalmTree", "D7", "10", "+{%_Choppin_Away_Gains", "2"],
        ["ToiletTree", "D5", "10", "+{%_Choppin_Speed", "4"],
        ["StumpTree", "D6", "10", "+{%_Total_Accuracy", "3"],
        ["SaharanFoal", "D8", "10", "+{%_Choppin_Away_Gains", "2.5"],
        ["Tree7", "F2", "10", "+{%_Choppin_Speed", "6"],
        ["AlienTree", "F13", "10", "+{%_Total_Choppin_Efficiency", "8", ],
        ["Tree8", "F12", "10", "+{%_Choppin_Speed", "7"],
        ["Fish4", "D11", "10", "+{%_Fishing_Away_Gains", "2"],
        ["Fish5", "F20", "8", "+{%_Total_Fishing_Efficiency", "8"],
        ["Fish6", "F21", "10", "+{%_Fishing_Speed", "4"],
        ["Fish7", "F22", "10", "+{%_Fishing_EXP", "10"],
        ["Fish8", "F23", "10", "+{%_Fishing_Away_Gains", "3"],
        ["Bug3", "D10", "10", "+{%_Catching_EXP", "5"],
        ["Bug4", "D9", "10", "+{%_Catching_Away_Gains", "2"],
        ["Bug5", "F8", "10", "+{%_Total_Catching_Efficiency", "7"],
        ["Bug6", "F9", "10", "+{%_Catching_Away_Gains", "2.5"],
        ["Bug7", "F14", "10", "+{%_Total_Catching_Efficiency", "8"],
        ["SoulCard1", "D17", "3", "+{%_Defence_from_Equipment", "3"],
        ["SoulCard2", "D18", "3", "+{_Starting_Pts_in_Worship", "4"],
        ["SoulCard3", "F3", "3", "+{_Starting_Pts_in_Worship", "6"],
        ["SoulCard4", "F10", "4", "+{%_Max_Charge", "7"],
        ["CritterCard1", "D19", "4", "+{%_Shiny_Critter_Chance", "3"],
        ["CritterCard2", "D20", "4", "+{%_Trapping_Efficiency", "5"],
        ["CritterCard3", "D21", "4", "+{%_Trapping_EXP", "5"],
        ["CritterCard4", "F4", "4", "+{%_Shiny_Critter_Chance", "5"],
        ["CritterCard5", "F5", "4", "+{%_EXP_from_monsters", "1.25"],
        ["Blank", "A0", "10", "+{%", "3"],
    ],
    [
        ["sheep", "E0", "11", "+{%_Defence_from_Equipment", "3"],
        ["flake", "E1", "12", "+{_Base_STR", "7"],
        ["stache", "E2", "13", "+{%_Card_Drop_Chance", "9"],
        ["bloque", "E3", "14", "+{_Base_AGI", "7"],
        ["mamoth", "E4", "15", "+{%_Total_HP", "3.5"],
        ["snowball", "E5", "15", "+{%_Total_Damage", "3"],
        ["penguin", "E6", "15", "+{_Base_WIS", "7"],
        ["thermostat", "E7", "15", "+{%_Critical_Damage", "4"],
        ["glass", "E8", "17", "+{_Base_LUK", "7"],
        ["snakeB", "E9", "17", "+{%_MP_regen_rate", "5"],
        ["speaker", "E10", "17", "+{%_Total_Drop_Rate", "3.5"],
        ["eye", "E11", "17", "+{%_Total_Accuracy", "5"],
        ["ram", "E14", "20", "+{_Weapon_Power", "2"],
        ["skele", "E12", "15", "+{%_Critical_Chance", "1"],
        ["skele2", "E13", "15", "+{%_Total_Damage", "3"],
        ["Crystal2", "E15", "10", "+{%_EXP_from_monsters", "3"],
    ],
    [
        ["Starfire", "F16", "12", "+{%_Mining_EXP", "8"],
        ["Dreadlo", "F29", "15", "+{%_Mining_Away_Gains", "3"],
        ["Godshard", "F39", "400", "+{%_Forge_Cap_and_SPD_(Passive)", "30", ],
        ["Prehistrium", "F44", "5000", "+{%_Mining_Away_Gains", "5"],
        ["Tree9", "F24", "12", "+{%_Choppin_Away_Gains", "3"],
        ["Tree10", "F25", "15", "+{%_Choppin_Speed", "8"],
        ["Tree12", "F34", "15", "+{%_Total_Choppin_Efficiency", "10"],
        ["Tree13", "F35", "15", "+{%_Choppin_Away_Gains", "4"],
        ["Tree14", "F40", "1000", "+{%_Choppin_Away_Gains", "5"],
        ["Fish9", "F30", "15", "+{%_Fishing_EXP", "15"],
        ["Fish10", "F31", "18", "+{%_Total_Fishing_Efficiency", "12"],
        ["Fish11", "F32", "24", "+{%_Fishing_Away_Gains", "3.5"],
        ["Fish12", "F33", "30", "+{%_Fishing_Speed", "7"],
        ["Bug8", "F15", "10", "+{%_Catching_Speed", "4"],
        ["Bug9", "F26", "12", "+{%_Total_Catching_Efficiency", "10"],
        ["Bug10", "F27", "15", "+{%_Catching_Away_Gains", "3"],
        ["Bug12", "F37", "15", "+{%_Total_Catching_Efficiency", "5"],
        ["Bug13", "F38", "15", "+{%_Catching_Speed", "5"],
        ["Bug14", "F46", "1000", "+{%_Total_Catching_Efficiency", "8", ],
        ["CritterCard6", "F6", "5", "+{%_Shiny_Critter_Chance", "6"],
        ["CritterCard7", "F7", "6", "+{%_Skill_AFK_gain_rate", "1"],
        ["CritterCard8", "F17", "7", "+{%_Trapping_Efficiency", "7"],
        ["CritterCard9", "F18", "9", "+{%_Trapping_EXP", "8"],
        ["CritterCard10", "F19", "12", "+{%_Shiny_Critter_Chance", "8", ],
        ["CritterCard11", "F47", "50", "+{%_Shiny_Critter_Chance", "15", ],
        ["SoulCard5", "F11", "5", "+{%_Charge_Rate", "5"],
        ["SoulCard6", "F28", "7", "+{%_Max_Charge", "10"],
        ["SoulCard7", "F36", "7", "+{%_Charge_Rate", "7"],
        ["SoulCard8", "F45", "250", "+{_Starting_Pts_in_Worship", "50", ],
        ["SpelunkingCard0", "F41", "100", "+{%_Spelunking_EXP", "4"],
        ["SpelunkingCard1", "F42", "300", "+{%_Spelunking_Efficiency", "8", ],
        ["SpelunkingCard2", "F43", "3000", "+{%_Spelunking_AFK_Gain", "2", ],
        ["SpelunkingCard3", "F48", "40000", "+{%_Spelunking_EXP", "8", ],
        ["SpelunkingCard4", "F49", "150000", "+{%_Spelunking_AFK_Gain", "2", ],
        ["SpelunkingCard5", "F50", "2500000", "+{%_Spelunking_EXP", "15", ],
        ["SpelunkingCard6", "F51", "4000000", "+{%_Spelunking_EXP", "30", ],
        ["Blank", "A0", "10", "+{%", "3"],
        ["Blank", "A0", "10", "+{%", "3"],
        ["Blank", "A0", "10", "+{%", "3"],
        ["Blank", "A0", "10", "+{%", "3"],
    ],
    [
        ["mushP", "G1", "15", "+{%_Money_from_Monsters", "8"],
        ["w4a2", "G2", "17", "+{%_Breeding_EXP_(Passive)", "5"],
        ["w4a3", "G3", "18", "+{%_Defence_from_Equipment", "4"],
        ["demonP", "G4", "19", "+{%_Crystal_Mob_Spawn_Chance", "15"],
        ["w4b2", "G6", "20", "+{_Star_Talent_Pts_(Passive)", "5"],
        ["w4b1", "G5", "21", "+{_Base_WIS", "12"],
        ["w4b3", "G7", "22", "+{%_Lab_EXP_gain", "4"],
        ["w4b4", "G8", "23", "+{_Weapon_Power", "2.5"],
        ["w4b5", "G9", "24", "+{_Base_AGI", "12"],
        ["w4c1", "G10", "26", "+{%_Multikill_per_tier", "1.5"],
        ["w4c2", "G11", "27", "+{_Base_STR", "12"],
        ["w4c3", "G12", "28", "+{%_Critical_Chance_(Passive)", "1.5"],
        ["w4c4", "G13", "30", "+{%_All_Stat", "0.5"],
        ["Crystal3", "G14", "10", "+{px_Line_Width_(Passive)", "2"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
    ],
    [
        ["w5a1", "H1", "25", "+{%_Multikill_per_tier", "2"],
        ["w5a2", "H2", "28", "+{%_Defence_from_Equipment", "5"],
        ["w5a3", "H3", "32", "+{%_Total_Drop_Rate", "6"],
        ["w5a4", "H4", "35", "+{%_Skill_EXP_(Passive)", "5"],
        ["w5a5", "H5", "45", "+{%_Divinity_EXP_(Passive)", "6"],
        ["w5b1", "H6", "48", "+{%_Money_from_mobs_(Passive)", "7"],
        ["w5b2", "H7", "52", "+{_Weapon_Power_(Passive)", "1"],
        ["w5b3", "H8", "60", "+{%_Total_Damage", "4.5"],
        ["w5b4", "H9", "65", "+{%_EXP_from_monsters", "4"],
        ["w5b5", "H10", "70", "+{_Base_LUK", "15"],
        ["w5b6", "H11", "75", "+{%_Mining_Speed", "6"],
        ["w5c1", "H12", "80", "+{%_Sailing_Speed_(Passive)", "4"],
        ["w5c2", "H13", "100", "+{%_All_Stat", "1"],
        ["caveB", "H15", "5000", "+{%_Villager_EXP_(Passive)", "4"],
        ["caveC", "H16", "10000", "+{%_Total_Drop_Rate_(Passive)", "4", ],
        ["caveD", "H17", "1000000", "+{%_Total_Drop_Rate_(Passive)", "6", ],
        ["Crystal4", "H14", "15", "+{%_Skill_Efficncy_(Passive)", "3", ],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
    ],
    [
        ["w6a1", "I1", "50", "+{%_Total_Damage", "5"],
        ["w6a2", "I2", "60", "+{%_DEF_from_Equips_(Passive)", "3"],
        ["w6a3", "I3", "75", "+{%_All_Stat", "1.5"],
        ["w6a4", "I4", "85", "+{%_Sneaking_EXP_(Passive)", "3"],
        ["w6a5", "I5", "100", "+{%_Multikill_per_tier", "3"],
        ["w6b1", "I6", "150", "+{%_Summoning_EXP_(Passive)", "3"],
        ["w6b2", "I7", "170", "+{%_Farming_EXP_(Passive)", "2"],
        ["w6b3", "I8", "200", "+{%_Skill_AFK_gain_rate", "2"],
        ["w6b4", "I9", "250", "+{%_Jade_Coin_gain_(Passive)", "4"],
        ["w6c1", "I10", "400", "+{%_Cooking_Spd_Multi_(Passive)", "5", ],
        ["w6c2", "I11", "500", "+{_Base_LUK", "20"],
        ["w6d1", "I12", "900", "+{%_Fighting_AFK_(Passive)", "1"],
        ["w6d2", "I13", "1300", "+{%_Total_Drop_Rate", "8"],
        ["w6d3", "I14", "2500", "+{%_All_AFK_Gains(Passive)", "1.5"],
        ["Crystal5", "I15", "5000", "+{%_Sneaking_Stealth_(Passive)", "4", ],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
    ],
    [
        ["w7a1", "J1", "5000", "+{%_Spelunking_Efficiency", "7"],
        ["w7a2", "J2", "7000", "+{%_Total_Damage_Multi", "3"],
        ["w7a3", "J3", "8500", "+{%_Class_EXP_Multi", "3"],
        ["w7a4", "J4", "11000", "+{%_Spelunking_AFK_Gain", "3"],
        ["w7a5", "J5", "15000", "+{%_Spelunk_POW_(Passive)", "4"],
        ["w7a6", "J6", "25000", "+{%_Spelunking_EXP", "3"],
        ["w7a7", "J7", "35000", "+{%_Spelunk_Amber_(Passive)", "5"],
        ["w7a8", "J8", "65000", "+{%_Class_EXP_Multi", "3"],
        ["w7a9", "J9", "100000", "+{%_Daily_Coral_(Passive)", "2"],
        ["w7a10", "J10", "150000", "+{%_Stamina_Regen_(Passive)", "2", ],
        ["w7a11", "J11", "250000", "+{%_Gallery_Bonus_(Passive)", "1", ],
        ["w7a12", "J12", "400000", "+{%_Drop_Rate_Multi", "1"],
        ["w7b1", "J13", "100000", "+{%_Research_EXP_(Passive)", "1"],
        ["w7b2", "J14", "300000", "+{%_Gaming_Bit_Multi_(Passive)", "20", ],
        ["w7b3", "J15", "500000", "+{%_Flaggy_Rate_Multi_(Passive)", "10", ],
        ["w7b4", "J16", "900000", "+{%_Research_EXP_(Passive)", "2"],
        ["w7b5", "J17", "1500000", "+{%_Farming_EVO_Multi_(Passive)", "50", ],
        ["w7b6", "J18", "3500000", "+{%_Class_EXP_Multi", "5"],
        ["w7b7", "J19", "6000000", "+{%_Drop_Rate_Multi", "1"],
        ["w7b8", "J20", "10000000", "+{%_Research_EXP_(Passive)", "3", ],
        ["w7b9", "J21", "20000000", "+{%_Drop_Rate_Multi", "1"],
        ["w7b10", "J22", "30000000", "+{%_Lumi_Hourly_Gains_(Passive)", "5"],
        ["w7b11", "J23", "20000000", "+{%_Research_AFK_gain_(Passive)", "1", ],
        ["w7b12", "J24", "40000000", "+{%_Spelunk_Amber_(Passive)", "10", ],
        ["Crystal6", "J99", "2500000", "+{%_Damage_Multi_(Passive)", "1.5", ],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
    ],
    [
        ["Ore1", "K1", "10000", "+{%_Mining_Effncy_Multi_(Passive)", "25"],
        ["Ore2", "K2", "20000", "+{%_Mining_EXP_Multi_(Passive)", "80"],
        ["Ore3", "K3", "50000", "+{%_Mining_Effncy_Multi_(Passive)", "50"],
        ["Ore4", "K4", "100000", "+{%_Multi_Ore_Drop_(Passive)", "5"],
        ["Ore5", "K5", "200000", "+{%_Mining_EXP_Multi_(Passive)", "150"],
        ["Ore6", "K6", "350000", "+{%_Mining_Effncy_Multi_(Passive)", "75"],
        ["Ore7", "K7", "500000", "+{%_Mining_Effncy_Multi_(Passive)", "100"],
        ["Ore8", "K8", "1000000", "+{%_Mining_EXP_Multi_(Passive)", "250"],
        ["Ore9", "K9", "2000000", "+{%_Multi_Ore_Drop_(Passive)", "7"],
        ["Ore10", "K10", "2500000", "+{%_Mining_EXP_Multi_(Passive)", "300"],
        ["Ore11", "K11", "5000000", "+{%_Mining_Effncy_Multi_(Passive)", "150"],
        ["Ore12", "K12", "10000000", "+{%_Mining_EXP_Multi_(Passive)", "500"],
        ["Ore13", "K13", "20000000", "+{%_Mining_Effncy_Multi_(Passive)", "200"],
        ["Ore14", "K14", "35000000", "+{%_Multi_Ore_Drop_(Passive)", "18"],
        ["Blank", "A0", "10", "+{%", "3"],
        ["Blank", "A0", "10", "+{%", "3"],
    ],
    [
        ["frogP", "X0", "1.5", "+{_Base_Dungeon_MP", "2"],
        ["frogD", "X1", "2", "+{%_Block_Chance", "2"],
        ["frogY", "X2", "2", "+{_Base_Dungeon_Damage", "1.5"],
        ["frogR", "X14", "2", "+{%_Dungeon_Card_Chance", "6"],
        ["frogW", "X15", "3", "+{%_Dungeon_Credits", "2.5"],
        ["frogGG", "X22", "5", "{%_to_start_with_RNG_orb_(Passive)", "20", ],
        ["frogGR", "X3", "1.5", "{%_to_start_with_RNG_orb_(Passive)", "15", ],
        ["frogGR2", "X4", "1.5", "+{%_Dungeon_Flurbos", "4"],
        ["frogGR3", "X5", "1.5", "+{%_Dungeon_Credits", "5"],
        ["frogGR4", "X21", "1", "+{%_Dungeon_Move_Speed", "7"],
        ["target", "X6", "2", "+{_Base_Dungeon_HP", "2"],
        ["rocky", "X7", "2", "+{%_Dungeon_Card_Chance", "8"],
        ["steakR", "X9", "2", "+{%_Dungeon_Money", "6"],
        ["totem", "X16", "2", "+{%_RNG_item_rarity", "10"],
        ["cactus", "X8", "2", "+{%_Dungeon_Boss_Dmg", "3"],
        ["potatoB", "X10", "5", "+{%_Dungeon_MP_regen", "5"],
        ["snakeZ", "X11", "1.5", "+{%_Dungeon_Drop_Rate", "4"],
        ["snakeZ2", "X12", "1.5", "+{%_Total_Dungeon_Dmg", "5"],
        ["snakeZ3", "X13", "1.5", "+{%_Dungeon_Flurbos", "5"],
        ["iceknight", "X17", "8", "+{%_Dungeon_MP_regen", "8"],
        ["iceBossZ", "X18", "2", "+{%_Dungeon_Card_Chance", "15"],
        ["iceBossZ2", "X19", "1.5", "+{%_Dungeon_Credits", "8"],
        ["iceBossZ3", "X20", "1.5", "+{%_Total_Dungeon_Dmg", "8"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
    ],
    [
        ["slimeB", "Z26", "2", "+{_Weapon_Power", "2"],
        ["babayaga", "Z0", "1.5", "+{%_Money_from_Monsters", "10"],
        ["poopBig", "Z1", "1.5", "+{%_Total_Damage", "5"],
        ["poopD", "A15", "1", "+{%_Fighting_AFK_gain_rate", "1"],
        ["wolfA", "Z2", "1.5", "+{%_Skill_AFK_gain_rate", "2.5"],
        ["wolfB", "Z4", "1.5", "+{%_Fighting_AFK_gain_rate", "2.5"],
        ["wolfC", "Z14", "10", "+{_Weapon_Power", "3"],
        ["babaHour", "Z5", "1.5", "+{%_Double_AFK_claim_chance", "3"],
        ["babaMummy", "Z6", "1.5", "+{%_Total_Drop_Rate", "6"],
        ["Boss2A", "Z3", "1.5", "+{%_EXP_from_monsters", "5"],
        ["Boss2B", "Z7", "1.5", "+{%_Skill_EXP", "3.75"],
        ["Boss2C", "Z15", "11", "+{_Star_Talent_Pts_(Passive)", "15"],
        ["mini3a", "Z12", "5", "+{%_Money_from_Monsters", "12"],
        ["Boss3A", "Z8", "1.5", "+{%_Cog_Build_Spd_(Passive)", "8"],
        ["Boss3B", "Z9", "1.5", "+{%_Shrine_Effects_(Passive)", "5"],
        ["Boss3C", "Z16", "12", "+{%_All_Stat", "1.5"],
        ["mini4a", "Z13", "5", "+{%_Cooking_EXP_gain", "6"],
        ["Boss4A", "Z10", "2", "+{%_Kitchen_Speed_(Passive)", "6"],
        ["Boss4B", "Z11", "2", "+{%_All_Skill_Efficiency", "10"],
        ["Boss4C", "Z17", "4", "+{%_Total_Damage", "7"],
        ["mini5a", "Z24", "4", "+{%_Total_Drop_Rate_(Passive)", "1.5", ],
        ["Boss5A", "Z18", "3", "+{%_Sailing_Speed_(Passive)", "6"],
        ["Boss5B", "Z19", "4", "+{%_EXP_from_monsters", "8"],
        ["Boss5C", "Z20", "5", "+{%_Money_from_Monsters", "18"],
        ["mini6a", "Z25", "5", "+{%_Fighting_AFK_gain_rate", "2.5"],
        ["Boss6A", "Z21", "6", "+{%_Total_Drop_Rate", "12"],
        ["Boss6B", "Z22", "9", "+{%_Total_Damage_Multi", "8"],
        ["Boss6C", "Z23", "13", "+{%_Multikill_per_tier", "20"],
        ["fm_rat", "Z27", "100000000", "+{%_Masterclass_Drops_(Passive)", "1", ],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
    ],
    [
        ["ghost", "Y0", "2", "+{%_Monster_EXP_While_Active", "3"],
        ["xmasEvent", "Y1", "1.5", "+{%_Total_Drop_Rate", "3"],
        ["xmasEvent2", "Y2", "1.5", "+{%_Money_from_Monsters", "3"],
        ["slimeR", "Y3", "2", "+{%_Defence_from_Equipment", "3"],
        ["loveEvent", "Y4", "1.5", "+{%_Total_HP", "5"],
        ["loveEvent2", "Y5", "1.5", "+{%_Boost_Food_Effect", "4"],
        ["loveEvent3", "Y15", "1.5", "+{%_EXP_from_monsters", "3"],
        ["sheepB", "Y6", "3", "+{%_MP_regen_rate", "3"],
        ["snakeY", "Y7", "3", "+{_Base_LUK", "3"],
        ["EasterEvent1", "Y8", "1.5", "+{%_Card_Drop_Chance", "1"],
        ["EasterEvent2", "Y9", "1.5", "+{%_Critical_Damage", "1"],
        ["shovelY", "Y13", "4", "+{_Base_Defence", "2"],
        ["crabcakeB", "Y10", "4", "+{%_Total_Drop_Rate", "3"],
        ["SummerEvent1", "Y11", "8", "+{%_Fishing_Away_Gains", "1"],
        ["SummerEvent2", "Y12", "8", "+{%_Catching_EXP", "4"],
        ["xmasEvent3", "Y14", "1", "+{%_Defence_from_Equipment", "3"],
        ["springEvent1", "Y16", "1", "+{%_Class_EXP_(Passive)", "2"],
        ["springEvent2", "Y17", "1", "+{%_All_Skill_EXP_(Passive)", "2", ],
        ["fallEvent1", "Y18", "3", "+{_Star_Talent_Pts_(Passive)", "4", ],
        ["anni4Event1", "Y19", "4", "+{%_Drop_Rate_(Passive)", "2"],
        ["cropfallEvent1", "Y20", "6", "+{%_Gold_Food_Effect_(Passive)", "4", ],
        ["xmasEvent4", "Y21", "1", "+{%_Catching_Away_Gains", "2"],
        ["luckEvent1", "Y22", "5", "+{%_Drop_Rate_(Passive)", "3"],
        ["luckEvent2", "Y23", "5", "+{%_Money_from_Monsters", "4"],
        ["anni5Event1", "Y24", "6", "+{%_Gold_Food_Effect_(Passive)", "5", ],
        ["fallEvent2", "Y25", "5", "+{%_Total_Damage_(Passive)", "1", ],
        ["xmasEvent5", "Y26", "6", "+{%_Class_EXP_(Passive)", "2"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
        ["Blank", "A0", "10", "+{%_Base_HP", "3"],
    ],
]
#Inventory bags and bonuses
# Unknown source. This dict has been backwards engineered from JSON data
inventory_bags_dict = {
    0:1,
    1:1,
    2:1,
    3:2,
    4:2,
    5:2,
    6:2,
    7:2,
    20:4,
    21:4,
    22:4,
    23:4,
    24:4,
    25:4,
    100:2,
    101:2,
    102:4,
    103:4,
    104:1,
    105:1,
    106:1,
    107:1,
    108:2,
    109:3,
    110:1,
    111:3,
    112:8,
    113:1,
    114:1,
    115:1,
}
inventory_accountwide_bags = ['4th Anniversary Bag']
inventory_other_sources_dict = {
    'Default': {
        'Description': 'Base',
        'Max Slots': 16,
        'Image': 'ui-inventory-bag-0'
    },
    'Autoloot': {
        'Description': 'Autoloot Bundle',
        'Max Slots': 5,
        'Image': 'cash',
        'Resource': 'cash'
    },
    'Secret Pouch': {
        'Description': f"{{{{ Event Shop|#event-shop }}}}: Secret Pouch",
        'Max Slots': 3,
        'Image': 'event-shop-12',
        'Resource': 'event-point'
    },
    # The 4th anniversary bag is funky. If you claim it on Character1 but don't log into EVERY other character once, they wouldn't be
    # marked as owning it in the JSON. The alternative here is moving it to Account Wide and checking if it is present on ANY character
    # so all characters get proper credit for it.
    'Fourth Anni': {
        'Description': '4th Anniversary Bag (Limited Availability)',
        'Max Slots': 8,
        'Image': 'x4th-anniversary-bag'
    },
    'bon_f': {
        'Description': 'Eternal Hunter Bundle',
        'Max Slots': 8,
        'Image': 'eternal-hunter-bag',
        'Resource': 'cash'
    },
}

# Last updated in v2.43 Nov 12
inventory_slots_max_usable = (
        sum(inventory_bags_dict.values())
        + inventory_other_sources_dict['Default']['Max Slots']
        + inventory_other_sources_dict['Autoloot']['Max Slots']
        + inventory_other_sources_dict['bon_f']['Max Slots']
        + inventory_other_sources_dict['Secret Pouch']['Max Slots']
        + inventory_other_sources_dict['Fourth Anni']['Max Slots']
)
inventory_slots_max_usable_without_bundles = (
        inventory_slots_max_usable
        - inventory_other_sources_dict['Autoloot']['Max Slots']
        - inventory_other_sources_dict['bon_f']['Max Slots']
)

# Storage chests and bonuses
# Unknown source. This dict has been backwards engineered from JSON data
storage_chests_dict = {
    0:3,
    1:3,
    2:3,
    3:3,
    4:3,
    5:4,
    6:4,
    7:4,
    8:4,
    9:5,
    10:5,
    11:5,
    12:5,
    13:6,
    14:5,
    15:6,
    16:6,
    17:6,
    18:6,
    19:7,
    20:7,
    21:8,
    22:9,
    23:9,
    24:9,
    25:9,
    26:9,
    27:10,
    28:5,
    29:6,
    30:9,
    31:9,
    32:9,
    33:9,
    34:9,
    35:9,
    36:9,
    37:9,
    38:9,
    39:9,
    40:9,
    41:9,
    100:3,
    101:3,
    102:4,
    103:4,
    104:3,
    105:16,
    106:16,
    107:16
}
storage_chests_item_slots_max = (
    sum(storage_chests_dict.values())
)
# Event Shop bonuses only have a description in the source
storage_event_shop_slots = {
    'Storage Chest': 12,
    'Storage Vault': 16,
}
storage_vault_upgrades = ['Storage Slots']
storage_building_slots_per_level = {
    'Chest Space': 2,
}
storage_gem_shop_slots = {
    'Storage Chest Space': 9,
    'More Storage Space': 9,
}

# Class talents that stack per kill
class_kill_talents_dict = {
    'Archlord of the Pirates': {
        'Talent Number': 328,
        'Bonus': 'Drop Rate and Class EXP',
        'Kills OptLacc': 139,
        'Farm Label': "Farm more Plunder Kills with Siege Breaker for Drop Rate"
                      "<br>Crystal Setup at W5 Citringes for ~20k per day",
        'Resource': 'pirate-flag',
    },
    'King of the Remembered': {
        'Talent Number': 178,
        'Bonus': 'Printer Output',
        'Kills OptLacc': 138,
        'Farm Label': "Farm more Orb stacks with Divine Knight for Printer Output"
                      "<br>Crystal Setup at any world you need Crystal loot from",
        'Resource': 'orb-of-remembrance',
    },
    'Wormhole Emperor': {
        'Talent Number': 508,
        'Bonus': 'Damage',
        'Kills OptLacc': 152,
        'Farm Label': "Farm more Wormhole kills with Elemental Sorcerer for Damage"
                      "<br>Generally alongside farming Rare Drops, such as Dark Lanterns",
        'Resource': 'dimensional-wormhole',
    },
}

#Gem Shop
gem_shop_section_names = ['Oddities', 'Usables', 'Bonuses']
gem_shop_subsection_names = [
    ['Caverns', 'Time Skips', 'Premium Stones', 'Placeholder1', 'Placeholder2', 'Chat Rings'],
    ['Time Candy', 'Inventory and Storage', "Dailies N' Resets", 'Cards', 'Goods and Services', 'Limited Specials'],
    ['W1&2', 'W3', 'W4', 'W5', 'W6', 'W7']
]
gem_shop_unimplemented_sections = [
    'Premium Stones', 'Placeholder1', 'Placeholder2', 'Chat Rings'
]
#`MTXinfo = function` in source. Last updated in v2.562
MTXinfo = [[["Quest90 2_HOUR_LANTERN Gives_you_a_Lantern_usable_item,_use_it_to_instantly_get_2_hours_of_ALL_cavern_progress!!_____(Except_for_skilling_caverns,_like_Motherlode)_____________This_item_restocks_each_day. 160 0 8 1 0".split(" "), "GemP40 PARALLEL_VILLAGERS Permanently_get_a_2x_EXP_boost_for_the_villager_of_your_choice!_@_You_can_only_buy_this_once_per_villager. 780 1 5 0 0".split(" "), "GemP41 RESOURCE_BOOST Permanently_get_a_1.50x_boost_to_resources_collected_from_The_Well_and_The_Harp_caverns!_Two_purchases_would_mean_2.00x_resources,_three_purchases_are_2.50x,_etc. 420 2 10 0 15".split(" "), "Blank NAME_OF_ITEM desc 250 3 100000 1 0".split(" "), "GemP42 CONJUROR_PTS Gives_you_+1_Conjure_Point_to_invest_in_bonuses!_If_you_haven't_rescued_Cosmo_the_Conjuror_Villager_yet,_you'll_want_to_hold_off_buying_any_of_these. 330 4 12 0 15".split(" "), "GemP43 OPAL Gives_you_+1_Opal_to_invest_into_villagers!_You'll_find_most_of_your_opals_in_the_caverns,_but_some_____________________ended_up_here!__________________NOTE:_You_can_only_buy_4_per_day. 250 5 60 0 0".split(" "), "Blank NAME_OF_ITEM desc 3000 6 100000 1 0".split(" "), "Blank NAME_OF_ITEM desc 200 7 100000 1 0".split(" ")], ["Quest72 BOTTLED_WIND ____Gives_you_a_bottled_wind_item._Use_it_in_your_______player_inventory_to_instantly_get_6_hours_of___________________________sailing_progress!_______________________This_item_restocks_each_day. 240 128 4 1 0".split(" "), "Quest73 GAMING_FERTILIZER Gives_you_a_gaming_fertilizer_item._Use_it_in_your____player_inventory_to_instantly_get_8_hours_of_________________________gaming_progress!_____________________This_item_restocks_each_day. 290 132 2 1 0".split(" "), "GemP30 SAND_OF_TIME Gives_you_a_Sand_of_Time_usable_item._Use_it_in_your_player_inventory_to_instantly_get_6_hours_of_________Sneaking_progress_for_all_Ninja_Twins!___________This_item_restocks_each_day. 110 138 6 1 0".split(" "), "Quest81 COMPOST_BAG Gives_you_a_Compost_Bag_usable_item._Use_it_in_your_player_inventory_to_instantly_get_4_hours_of_____Farming_growth_for_all_your_crops,_instantly!________This_item_restocks_each_day. 295 150 2 1 0".split(" "), "Quest82 SUMMONER_STONE Gives_you_a_Summoner_Stone_usable_item_Use_it_in_your_player_inventory_to_instantly_get_4_hours____________of_Summoning_Essence,_instantly!____________This_item_restocks_each_day. 95 151 9 1 0".split(" "), "Quest108 STAMINA_BATTERY Gives_you_a_Stamina_Battery_usable_item_Use_it_in_your_player_inventory_to_instantly_get_FULL____________Stamina_for_ALL_your_players,_instantly!____________This_item_restocks_each_day. 595 13 1 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 14 1 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 15 1 1 0".split(" ")], ["StonePremSTR STR_STONE Gives_+5_STR_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop! 200 95 100000 1 0".split(" "), "StonePremAGI AGI_STONE Gives_+5_AGI_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop! 200 96 100000 1 0".split(" "), "StonePremWIS WIS_STONE Gives_+5_WIS_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop! 200 97 100000 1 0".split(" "), "StonePremLUK LUK_STONE Gives_+5_LUK_to_the_applied_item,_and_has_a_100%_Success_Rate._Can_ONLY_be_used_on_Premium_Equipment_bought_in_the_Gem_Shop! 175 98 100000 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 99 1 1 0".split(" "), "Ht HAT_PREMIUMIFIER Turns_any_normal_hat_into_a_premium_hat!_This_is_the_same_item_buyable_in_the_Cosmetics_section,_but_I'm_putting_it_here_also_since_it_works_great_with_the_Premium_Hat_Swapper_Stone! 250 100 100000 1 0".split(" "), "StonePremStatswap PREMIUM_HAT_SWAPPER Put_two_hats_on_either_side_of_this_stone,_and_it'll_swap_the_special_bonuses_between_them!_Works_with_Premium_hats,_as_well_as_normal_hats_that_you've_Premium-ified! 25 101 100000 1 0".split(" "), "StonePremRestore PREMIUM_STONE_REFUND Use_this_on_a_premium_hat_to_refund_all_Premium_Stones_used_on_it,_and_reset_the_hat_back_to_starting_stats._No,_this_does_not_reset_upgrades_on_regular_items_lol 30 102 100000 1 0".split(" ")], ["EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 16 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 17 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 18 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 19 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 20 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 21 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 22 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 23 1 1 0".split(" ")], ["EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 32 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 33 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 34 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 35 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 36 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 37 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 38 1 1 0".split(" "), "EquipmentHats1 NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 39 1 1 0".split(" ")], ["EquipmentRingsChat1 LOVERS_CHAT_RING _ 300 24 100000 1 0".split(" "), "EquipmentRingsChat2 ALL_NATURAL_CHAT_RING _ 250 25 100000 1 0".split(" "), "EquipmentRingsChat4 BANDIT_BOB_CHAT_RING _ 350 26 100000 1 0".split(" "), "EquipmentRingsChat5 BUBBLE_POP_CHAT_RING _ 325 27 100000 1 0".split(" "), "EquipmentRingsChat6 EYES_OF_CTHULU_CHAT_RING _ 400 28 100000 1 0".split(" "), "EquipmentRingsChat3 MONEY_TALKS_CHAT_RING _ 2500 31 100000 1 0".split(" "), "EquipmentRingsChat9 HONK_RING _ 300 29 100000 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 30 100000 1 0".split(" ")]], [["Timecandy1 JUST_ONE,_PLEASE Gives_you_a_single_1_Hour_Candy! 40 47 4 1 0".split(" "), "Timecandy2 BABY'S_FIRST_LOLLY Gives_a_random_Time_Candy._The_chances_are:_34%_for_1_Hr,_33%_for_2_Hr,_and_33%_for_4_Hr. 80 48 4 1 0".split(" "), "Timecandy3 KID_IN_A_CANDY_STORE Gives_a_random_Time_Candy._The_chances_are:_50%_for_2_Hr,_25%_for_4_Hr,_18%_for_12_Hr,_and_7%_for_24_Hr. 150 49 4 1 0".split(" "), "Timecandy4 ABSOLUTE_SUGAR_MANIAC Gives_a_random_Time_Candy._The_chances_are:_33%_for_4_Hr,_40%_for_12_Hr,_22%_for_24_Hr,_and_4%_for_72_Hr. 270 50 4 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 51 1 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 52 1 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 53 1 1 0".split(" "), "Blank COSMIC_CANDY Gives_1_Cosmic_Time_Candy,_which_can_give_up_to_500_HOURS_of_AFK_time!_On_average,_it_will_give_24_hrs. 325 54 100000 1 0".split(" ")], ["InvBag21 ITEM_BACKPACK_SPACE Gives_+4_extra_Item_Slots_for_your_backpack!_Applies_to_all_your_characters,_even_ones_you_haven't_made_yet! 200 55 6 1 25".split(" "), "InvStorage31 STORAGE_CHEST_SPACE Gives_+9_extra_Storage_Chest_Slots!_Storage_Chests_are_found_in_each_town,_and_the_items_you_put_in_are_shared_by_all_your_players! 175 56 12 1 25".split(" "), "GemP2 CARRY_CAPACITY Each_purchase_boosts_the_carry_capacity_by_+25%_for_all_your_characters._This_starts_working_immediately,_and_applies_to_every_item_type! 150 58 10 0 25".split(" "), "GemP8 FOOD_SLOT Gives_+1_extra_food_slot_for_all_characters,_forever!_Dont_worry,_4_food_slots_will_be_added_FOR_FREE_in_game_in_later_updates,_scattered_across_the_game! 450 59 2 0 300".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 60 1 1 0".split(" "), "InvStorage99 MORE_STORAGE_SPACE Gives_+9_extra_Storage_Chest_Slots!_Perfect_for_any_hoarding_tendencies_you_may_have! 450 109 10 1 12".split(" "), "GemQ9 CARD_PRESETS Lets_you_swap_between_different_card_loadouts_with_ease!_No_more_manually_swapping_cards_around_when_doing_different_things!_Each_purchase_gives_+1_preset_for_ALL_characters! 250 66 5 0 160".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 62 1 1 0".split(" ")], ["Pdaily0 DAILY_TELEPORTS Each_purchase_gives_+13_daily_teleports_every_day,_forever._You_can_use_these_on_the_Map_Screen._You_can_be_gone_for_up_to_6_days_and_claim_them_all_upon_your_return! 120 71 10 0 40".split(" "), "Pdaily1 DAILY_MINIGAME_PLAYS Each_purchase_gives_you_+4_additional_Daily_Minigame_Plays_across_your_account._These_dont_stack_from_day_to_day,_else_youd_be_swimmin'_in_them! 150 72 4 0 50".split(" "), "ResetCompleted REGULAR_TALENT_RESET Resets_all_your_talents_to_Lv_0,_and_fully_refunds_all_talent_points._This_does_NOT_reset_any_of_the_____________________Star_Tab_talents.__________________This_item_restocks_each_week. 200 73 10 1 0".split(" "), "ResetCompletedS STAR_TALENT_RESET Resets_all_the_talents_in_the_Star_Tab_to_Lv_0,_and_fully_refunds_all_talent_points._This_does_NOT_reset_other_talents,_only_ones_in_the_Star_Tab._This_item_restocks_each_week. 300 74 3 1 0".split(" "), "ClassSwap SUBCLASS_SWAP_TOKEN Lets_you_swap_subclass,_like_going_from_Barbarian_to_Squire._HOWEVER,_you_CANT_change_between_main_classes,_like_Warrior_or_Archer,_or_change_Elite_Classes_like_Blood_Berserker._Stock_refreshes_after_each_major_update. 500 75 2 1 250".split(" "), "ResetBox PANDORAS_OFFICE_BOX ____Resets_all_your_post_office_upgrades,_and____________refunds_all_boxes_spent._This_lets_you_choose__________different_post_office_box_upgrades!____________This_item_restocks_each_week. 250 76 1 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 77 1 1 0".split(" "), "ClassSwapC COMPLETE_CLASS_REDO Sets_you_back_to_being_a_Level_1_Beginner._Nothing_else_resets._You_can_then_redo_the_Class_quests_and_become_whatever_you_like._And_yea,_you_can_only_buy_ONE_of_these. 999 78 1 1 0".split(" ")], ["CardPack1 NEWBIE_CARD_PACK Contains_3_cards_from_._Has_a_15%_chance_to_give_at_least_one_Boss_Card._Card_Lv_Rarities_are:_50%_for_Lv_1,_35%_for_Lv_2,_and_15%_for_Lv_3. 200 64 100000 1 0".split(" "), "CardPack2 ANCIENT_CARD_PACK Contains_4_cards_from_any_set_in_the_game,_other_than_world_3_because_it's_not_out_yet._Has_a_40%_chance_to_give_at_least_one_Boss_Card._Card_Lv_Rarities_are:_26%_for_Lv_1,_30%_for_Lv_2,_27%_for_Lv_3,_and_17%_for_Lv_4. 425 65 100000 1 0".split(" "), "CardPack3 ETERNAL_CARD_PACK Blah 600 65 100000 1 0".split(" "), "CardPack5 GALAXY_CARD_PACK Blah 650 69 100000 1 0".split(" "), "GemP3 EXTRA_CARD_SLOT Lets_you_equip_another_card,_so_you_can_have_more_card_bonuses!_This_applies_to_all_characters,_and_is_recommended_before_buying_card_packs! 150 63 4 0 40".split(" "), "GemQ17 4_STAR_CARDIFIER Use_this_on_a_3_star_card_to_upgrade_it_to_4_stars!_You_can_use_it_on_any_3_star_card_you_have,_it's_up_to_you!_Each_purchase_allows_for_one_card_of_your_choice_to_be_upgraded. 325 67 100000 0 0".split(" "), "CardPack6 SMOLDERIN_CARD_PACK Blah 690 61 100000 1 0".split(" "), "CardPack7 SPIRIT_CARD_PACK Blah 720 70 100000 1 0".split(" ")], ["GemP11 SMOL_ARCADE_BALLS 30_arcade_balls._Use_these_at_the_Arcade,_found_at_the_clown_in_World_2_town! 100 79 100000 0 0".split(" "), "GemP12 MED_ARCADE_BALLS 100_arcade_balls._Use_these_at_the_Arcade,_found_at_the_clown_in_World_2_town!_+20%_better_value_compared_to_smol_ball_pack! 275 80 100000 0 0".split(" "), "GemP13 BIGGY_ARCADE_BALLS 500_arcade_balls._Use_these_at_the_Arcade,_found_at_the_clown_in_World_2_town!_+33%_better_value_compared_to_smol_ball_pack! 1250 81 100000 0 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 82 1 1 0".split(" "), "GemP15 WEEKLY_DUNGEON_BOOSTERS Get_an_additional_+3_Dungeon_runs_every_week,_FOREVER!_I_give_you_12_per_week_for_free,_so_buying_this_once,_for_example,_would_get_you_15_runs_every_week! 275 84 11 0 40".split(" "), "EquipmentKeychain0;TIER_1_KEYCHAIN;Gives_you_40_keychain_fragments,_enough_to_claim_a_Tier_1_Keychain_from_the_Frog_Dungeon_Lobby!_These_keychains_randomly_give_the_following_bonuses:_Base_Def, Accuracy,_Move_speed,_Base_Dmg,_Card_Drop_rate,_Money,_Base_Stat;150;86;100000;0;0".split(";"), "EquipmentKeychain8 TIER_2_KEYCHAIN Gives_you_120_keychain_fragments,_enough_to_claim_a_Tier_2_Keychain_from_the_Frog_Dungeon_Lobby!_These_keychains_randomly_give_the_following_bonuses:_%DEF,_Mining_XP,_Fishing_XP,_%DMG,_Drop_Rate,_Atk_speed,_Crit_chance,_Multikill 325 85 100000 0 0".split(" "), "EquipmentKeychain17 TIER_3_KEYCHAIN Gives_you_300_keychain_fragments,_enough_to_claim_a_Tier_3_Keychain_from_the_Frog_Dungeon_Lobby!_These_keychains_randomly_give_the_following_bonuses:_%DEF,_%Stat,_%AFK_gain,_%DMG,_mob_respawn,_Skilling_spd,_%All_stat 490 83 100000 0 0".split(" ")], ["RibbonBig16 LEGEND_TIER_RIBBON 30%_OFF!!!_Gives_you_a_random_ribbon_for_your_Ribbon_Shelf_in_World_4!_35%_chance_for_Tier_13,_30%_for_Tier_14,_20%_for_Tier_15,_10%_for_Tier_16,_and_5%_for_Tier_17! 690 87 20 0 0".split(" "), "EquipmentNametag12 MEGAFEATHER_NAMETAG Equip_this_nametag_to_make_your_nameplate_under_your_character_look_cooler!_Also_comes_with_a_nifty_1.20x_Damage_Multi! 1900 88 1 1 0".split(" "), "GemQ19 6_STAR_CARDIFIER FREEBIE!!_Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_use_in_the_Codex. 1 89 1 0 0".split(" "), "GemQ19 6_STAR_CARDIFIER Use_this_on_a_5_star_card_to_upgrade_it_to_6_stars!_You_get_to_choose_which_card_gets_upgraded,_no_randomness_involved!_Use_these_in_Codex. 880 90 5 0 0".split(" "), "Blank WORLD_3_KILL_RING All_kills_in_World_3_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_4_faster! 590 91 6 1 0".split(" "), "Blank WORLD_4_KILL_RING All_kills_in_World_4_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_5_faster! 685 92 6 1 0".split(" "), "Blank WORLD_5_KILL_RING All_kills_in_World_5_count_for_1.30x_for_opening_portals_to_the_next_map._Helps_you_get_to_World_6_faster! 810 93 6 1 0".split(" "), "Blank WORLD_6_KILLS_RING All_kills_in_World_6_count_1.30x_more_for_opening_portals_to_the_next_map._Helps_you_get_to_World_7_faster! 925 94 6 1 0".split(" ")]], [["GemP1 INFINITY_HAMMER Lets_you_produce_TWO_anvil_items_at_once!_Applies_to_all_characters_you_make._Stacks_with_other_bonuses_that_give_+1_anvil_hammer. 300 103 1 0 0".split(" "), "GemP4 BRIMSTONE_FORGE_SLOT Brimstone_slots_smelt_bars_50%_faster,_and_have_+50%_multi-bar_chance,_meaning_you'll_get_extra_bars_for_every_ore!_These_MULTIPLY_with_forge_upgrades,_so_they're_always_good! 100 104 16 0 0".split(" "), "GemP6 IVORY_BUBBLE_CAULDRONS Can_assign_+2_extra_players_to_this_cauldron._Also_has_1.5x_faster_brewing,_and_1.5x_higher_new_bubble_chance. 300 105 4 0 0".split(" "), "GemP7 BLEACH_LIQUID_CAULDRONS Can_assign_+1_extra_player_to_this_cauldron._Also_has_1.5x_higher_Liquid_Cap,_and_1.5x_faster_liquid_regeneration_rate._Unlike_the_Bubble_Cauldrons,_you_have_to_buy_these_in_order. 250 106 4 0 0".split(" "), "GemP5 OBOL_STORAGE_SPACE Every_purchase_gives_+4_Circle_Slots._Every_2nd_purchase_gives_+4_Square_Slots._Every_3rd_purchase_gives_+4_Hexagon_and_+4_Sparkle_Slots._So_buying_this_4_times_would_give_+16_Circles,_+8_square,_and_+4_Hexagon_and_Sparkle 125 57 12 0 0".split(" "), "GemP9 QUALITY_OBOL_STACK Gives_3_random_obols._Each_obol_has_a_70%_chance_to_be_Silver,_and_30%_chance_to_be_gold._Guaranteed_at_least_1_Gold_obol_per_stack! 250 107 100000 1 0".split(" "), "GemP10 MARVELOUS_OBOL_STACK Gives_3_random_obols._Each_obol_has_65%_chance_to_be_Gold,_25%_chance_to_be_Platinum,_and_10%_chance_to_be_Dementia_rarity._Guaranteed_at_least_1_Platinum_or_Dementia_Obol_per_stack! 550 108 100000 1 0".split(" "), "GemP17 SIGIL_SUPERCHARGE Each_purchase_gives_you_a_permanent_bonus_of_+20%_Sigil_EXP_gain!_Remember,_you_must_reach_World_4_before_you_can_level_up_sigils! 140 110 10 0 0".split(" ")], ["GemQ1 CRYSTAL_3D_PRINTER Unlocks_the_2nd_printer_chamber_to_print_stuff_in!_This_lets_you_print_two_things_at_once,_on_all_characters!_It_can_even_be_the_same_thing_twice! 875 111 1 0 0".split(" "), "GemQ2 MORE_SAMPLE_SPACES Unlocks_+1_space_to_take_samples_in._These_are_the_tiny_blue_squares._Buy_this_if_you_want_to_juggle_between_different_samples_without_having_to_retake_them_all_the_time. 250 112 6 0 40".split(" "), "GemQ3 BURNING_BAD_BOOKS Raises_the_minimum_level_of_books_from_the_Talent_Book_Library_by_+5._This_means_it's_more_likely_for_you_to_get_the_highest_possible_level_books! 250 113 4 0 75".split(" "), "GemQ4 PRAYER_SLOTS Lets_you_equip_+1_more_Prayer_at_the_same_time,_on_all_characters! 250 114 4 0 75".split(" "), "GemQ5 ZEN_COGS These_premium_cogs_are_the_best_in_the_game!_Yin_Cogs_have_the_best_base_stats!_Yang_Cogs_have_the_best_Surround_Effects!_Each_purchase_gives_1_of_each! 500 115 8 0 125".split(" "), "GemQ6 COG_INVENTORY_SPACE Each_purchase_gives_you_+4_cog_inventory_spaces,_to_store_all_your_cogs_in! 100 116 20 0 40".split(" "), "GemQ7 TOWER_BUILDING_SLOTS Unlocks_+1_more_slot_to_build_towers_in!_Remember,_each_slot_builds_at_your_FULL_build_rate,_so_this_upgrade_helps_massively_to_upgrade_all_your_towers_to_max_level! 350 117 4 0 100".split(" "), "GemQ8 FLUORESCENT_FLAGGIES Makes_your_flaggies_unlock_spaces_faster,_opening_up_your_board_for_more_cogs!_Each_purchase_boosts_Flaggy_rate_by_+50% 250 118 6 0 75".split(" ")], ["GemQ10 ROYAL_EGG_CAP Boosts_the_max_number_of_eggs_in_your_breeding_nest_by_+1._ALSO,_as_an_added_bonus,_you_get_1.10x_New_Mob_Breeding_Chance_for_each_time_you_buy_this! 350 119 5 0 50".split(" "), "GemQ11 RICHELIN_KITCHEN Upgrades_1_kitchen,_in_order_from_first_to_last,_to_a_Richelin_Kitchen!_These_have_3x_Meal_Cooking_Speed,_2x_New_Recipe_Speed,_and_40%_Cheaper_Upgrade_Costs! 250 120 10 0 40".split(" "), "GemQ12 CONSOLE_CHIP Gives_you_a_random_console_chip._There_are_currently_22_Chips_in_the_game,_so_you_have_a_1_in______22_chance_of_getting_any_particular_chip.______This_item_restocks_each_week. 385 121 7 0 0".split(" "), "GemQ13 MAINFRAME_JEWEL Gives_you_a_random_Jewel_that_you_don't_already____own._No_need_to_worry_about_duplicate_jewels!____This_item_restocks_each_week,_unless_you_own_all_Jewels,_then_it_wont_restock. 450 122 2 0 0".split(" "), "GemQ14 SOUPED_UP_TUBE Each_purchase_soups_up_2_lab_Tubes._Players_in_souped-up_tubes_get_2x_Lab_EXP_gain,_and_+30%_Line_Width._Keep_in_mind,_players_are_placed_in_tubes_in_chronological_order. 480 123 5 0 65".split(" "), "GemQ15 MOB_STORAGE Unlocks_12_Mob_storage_spaces,_which_is_an_entire_row!_ 325 124 12 0 55".split(" "), "GemQ16 FENCEYARD_SPACE Unlocks_2_Fenceyard_slots,_which_are_great_for_Breedability_Mobs_and_Shiny_Mobs! 275 125 6 0 45".split(" "), "GemP56 NEW_MEAL Each_purchase_unlocks_a_new_meal_type_to_cook!_You're_meant_to_unlock_all_the_meals_for_free_with_spices,_but_you_can_buy_them_here_instead_if_you're_having_trouble... 250 126 100000 0 0".split(" ")], ["GemP20 MIRACLE_CHEST Gives_you_1_Miracle_Chest_from_a_random_island!_These_have_20x_more_treasure_and_30x_higher_____Artifact_chance,_including_Ancient_Artifacts!______________This_item_restocks_each_day. 275 127 10 0 0".split(" "), "GemP53 DAVEY_JONES_TRAINING Each_purchase_boosts_the_following_Sailing_stats_by_1.50x:Boat_Travel_Speed,_Loot_Value_from_chests,_Artifact_Find_Chance,_and_Captain_EXP_gain_per_trip._Also_reduces_minimum_travel_time_by_4_minutes. 450 8 8 0 10".split(" "), "GemP21 CHEST_SLUGGO Increases_the_maximum_number_of_chests_your_sailing_Loot_Pile_can_hold_by_+1!_Also_adds_a_Chest_Sluggo_to_roam_around_your_dock!_(Note:Not_every_purchase_will_visually_add_another_slug,_it'd_be_too_chaotic!) 320 129 12 0 30".split(" "), "GemP26 ANCIENT_ARTIFACT Upgrades_a_random_artifact_you_own_to_its_ANCIENT_form!_100%_Success_chance,_no_foolin!_This_item_restocks_every_week._See_Guild_GP_claim_for_when_that_happens._You_must_own_a_normal_artifact_to_buy_this. 690 134 2 0 0".split(" "), "GemP22 DIVINITY_SPARKIE Boosts_the_amount_of_Divinity_Points_and_Divinity_EXP_gained_by_+25%_for_all_of_your_players!_Also_adds_a_divinity_sparkie_that_wanders_around_the_deity_volcanos,_pondering_its_existence. 250 130 8 0 50".split(" "), "GemP23 GOLDEN_SPRINKLER The_Sprinkler_in_the_garden,_which_instantly_regrows_sprouts,_now_has_a_30%_chance_to_not_use_up_its_charge!_Each_additional_purchase_boosts_this_chance_by_1.5x!_Instantly_unlocks_Sprinkler_if_not_unlocked_yet! 425 131 4 0 25".split(" "), "GemP24 LAVA_SPROUTS Increases_the_maximum_number_of_sprouts_your_garden_can_hold_by_+1!_Also_adds_a_small_lava_sprout_to_your_underground_gamer_lair,_which_complements_the_dankness_of_the_ground_walls! 360 133 6 0 40".split(" "), "GemP57 SNEHEBATU_LINK Your_entire_account_is_permanently_linked_to_Snehebatu!_This_means_you_always_get_his_Major_and_Minor_bonuses_without_being_linked,_so_you_can_link_to_a_different_divinity_and_get_THEIR_bonus! 950 9 1 0 0".split(" ")], ["GemP27 PLOT_OF_LAND Permanently_gives_you_+1_Land_Plot_to_grow_crops_in! 420 135 12 0 40".split(" "), "GemP28 PRISTINE_CHARM Gives_you_a_random_Pristine_Charm!_Find_it_in_your_Sneaking_Inventory._You_cannot_get_duplicates_from_this._This_item_restocks_each_day. 790 136 2 0 0".split(" "), "GemP29 SHROOM_FAMILIAR Adds_a_shroom_familiar_to_your_Summoning_Sanctuary,_which_gives_a_permanent_1.40x_bonus_to_all_Essence_gain. 650 137 6 0 10".split(" "), "GemP54 NOVELTY_JADE_COINS Each_purchase_boosts_your_jade_coin_gain_by_2x!_So_two_purchases_will_gives_4x,_then_8x,_then_16x,_then_32x,_then_a_super_64x! 460 10 7 0 20".split(" "), "GemP31 INSTAGROW_GENERATOR Each_purchase_gives_+2_daily_crop_instagrows_every_day_you_log_in,_forever._Also,_each_purchase_gives_+20%_additional_chance_for_+1_crop_when_fully_grown. 610 139 8 0 50".split(" "), "GemP32 LIFE_REFILL Refills_1_life_in_Summoning,_so_you_can_try_again_now_without_waiting_for_the_free_life_refill_you_get_every_day._This_restocks_every_day,_so_you_can_buy_15_every_day. 60 140 15 0 9".split(" "), "GemP55 KING_OF_ALL_WINNERS Boosts_all_of_your_Winner_Bonuses_from_summoning_by_1.10x!_So_if_you_bought_this_say,_three_times,_all_your_Winner_Bonuses_would_be_1.30x_bigger! 590 11 5 0 20".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 12 1 1 0".split(" ")], ["GemP48 GALLERY_SHOWCASES Gives_you_+1_gallery_slot,_wherein_Trophies_give_100%_of_their_bonuses_instead_of_30%!_Every_2nd_purchase_will_also_BOOST_a_slot_to_give_150%,_and_every_3rd_purchase_will_SUPERBOOST_a_slot_to_give_200%_bonus! 690 40 6 0 20".split(" "), "GemP49 MORE_CORAL Boosts_the_amount_of_coral_you_get_for_the_Coral_Reef_every_day_by_1.20x!_Buying_all_ten_would_thus_give_a_total_bonus_of_3.00x_coral! 330 41 10 0 15".split(" "), "GemP50 LEGEND_TALENT_PTS Gives_you_+1_point_to_spend_on_Whallamus'_Legend_Talents!_These_are_super_powerful_and_awesome,_so_I_don't_have_that_many_in_stock! 750 42 5 0 40".split(" "), "GemP51 SUPER_AUTO_MODE Each_purchase_lets_you_click_the_Auto_button_in_Spelunking_tunnels_1_additional_time_to_make_it_go_2x_faster!_Each_purchase_also_gives_2x_Spelunking_POW._NOTE:You_unlock_a_slow_version_of_Auto_Mode_for_free_later. 580 43 4 0 40".split(" "), "GemP52 BLING_BAGS Spelunking_objects_can_now_drop_Bling_Bags,_with_each_one_boosting_Amber_Gain_by_1.10x_for_the_entire_delve!_Each_purchase_here_boosts_the_chance_they_drop_by_1.50x! 490 44 8 0 0".split(" "), "Quest116 PROFESSIONAL_PAPERS Permanently_increase_your_AFK_Gains_for_Research_by_+2%_per_purchase!_Keep_in_mind_that_Research_AFK_Gains_is_capped_at_100% 350 45 10 0 30".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 46 1 1 0".split(" "), "Blank NAME_OF_ITEM DESCRIPTION_OF_ITEM GemCostNum 47 1 1 0".split(" ")]]]
gem_shop_dict = {
    purchasename.replace('_', ' ').title(): {
        'ItemCodename': itemcodename,
        'Description': description.replace('_', ' ').replace('@', ''),
        'Index': parse_number(index),
        'MaxLevel': parse_number(maxlevel),
        #There are a lot of placeholders with non-numbers such as _ or 'GemCostNum'
        'BaseGemCost': (parse_number(basegemcost, 0) if basegemcost.isnumeric() else 0),
        'IncrementGemCost': parse_number(incrementgemcost, 0) if incrementgemcost.isnumeric() else 0,
        'Section': gem_shop_section_names[sectionindex],
        'Subsection': gem_shop_subsection_names[sectionindex][subsectionindex]
    }
    for sectionindex, section in enumerate(MTXinfo)
    for subsectionindex, subsection in enumerate(section)
    for mtxinfoindex, (itemcodename, purchasename, description, basegemcost, index, maxlevel, _, incrementgemcost) in enumerate(subsection)
    if gem_shop_subsection_names[sectionindex][subsectionindex] not in gem_shop_unimplemented_sections
}

gem_shop_optlacc_dict = {
    'Dragonic Liquid Cauldron': {
        'Index': 123,
        'MaxLevel': 4,
        'ItemCodename': 'GemP18',
        'Description': "Turns your 1st Liquid Cauldron into a Dragonic Cauldron, or 2nd Liquid Cauldron if you bought this before. Dragonic Cauldrons give 2x Liquid Capacity, a bonus which stacks with the 1.5x from Bleach Liquid Cauldrons.",
        'BaseGemCost': 969,
        'IncrementGemCost': 0,
        'Section': gem_shop_section_names[1],
        'Subsection': gem_shop_subsection_names[1][5]
    },
    'Equinox Pingy': {
        'Index': 320,
        'MaxLevel': EmojiType.INFINITY.value,
        'ItemCodename': 'GemP44',
        'Description': "",
        'BaseGemCost': 0,
        'IncrementGemCost': 0,
        'Section': gem_shop_section_names[1],
        'Subsection': gem_shop_subsection_names[1][5]
    },
    'Rupie Slug': {
        'Index': 355,
        'MaxLevel': EmojiType.INFINITY.value,
        'ItemCodename': 'GemP38',
        'Description': "",
        'BaseGemCost': 0,
        'IncrementGemCost': 0,
        'Section': gem_shop_section_names[1],
        'Subsection': gem_shop_subsection_names[1][5]
    },
    'Exalted Stamps': {
        'Index': 366,
        'MaxLevel': EmojiType.INFINITY.value,
        'ItemCodename': 'GemP39',
        'Description': "",
        'BaseGemCost': 0,
        'IncrementGemCost': 0,
        'Section': gem_shop_section_names[1],
        'Subsection': gem_shop_subsection_names[1][5]
    },
    'Lifetime Tickets': {
        'Index': 382,
        'MaxLevel': EmojiType.INFINITY.value,
        'ItemCodename': 'GemP45',
        'Description': "",
        'BaseGemCost': 0,
        'IncrementGemCost': 0,
        'Section': gem_shop_section_names[1],
        'Subsection': gem_shop_subsection_names[1][5]
    },
}


# Names of the bundles aren't stored, but descriptions can be found in Source Code: GemPopupBundleMessages = function ()
# Last updated in v2.564
gem_shop_bundles_dict = {
    'bun_a': 'Lava Supporter Pack',
    'bun_b': 'New Year Pack',
    'bun_c': 'Starter Pack',
    'bun_d': 'Easter Bundle',
    'bun_e': 'Totally Chill Pack',
    'bun_f': 'Summer Bundle',
    'bun_g': 'Dungeon Bundle',
    'bun_h': 'Giftmas Bundle',
    'bun_i': 'Auto-Loot Pack',
    'bun_j': 'Outta This World Pack',
    'bun_k': 'Eggscellent Pack',
    'bun_l': 'Super Hot Fire Pack',
    'bun_m': 'Gem Motherlode Pack',
    'bun_n': 'Riftwalker Pack',
    'bun_o': "Bloomin' Pet Pack",
    'bun_p': 'Island Explorer Pack',
    'bun_q': 'Equinox Pack',
    'bun_r': 'Calm Serenity Pack',
    'bun_s': 'Sacred Methods Pack',
    'bun_t': 'Timeless Pack',
    'bun_u': 'Ancient Echos Pack',
    'bun_v': 'Deathbringer Pack',
    'bun_w': 'Windwalker Pack',
    'bun_x': 'Arcane Cultist Pack',
    'bun_y': 'Valenslime Day Pack',
    'bun_z': 'Fallen Spirits Pet Pack',
    'bon_a': 'Storage Ram Pack',
    # No bon_b yet
    'bon_c': 'Blazing Star Anniversary Pack',
    'bon_d': 'Midnight Tide Anniversary Pack',
    'bon_e': 'Lush Emerald Anniversary Pack',
    'bon_f': 'Eternal Hunter Pack',
    'bon_g': 'Gilded Treasure',
    'bon_h': "Lil' Squirrel Pack",
    'bon_i': 'Ocean Raider Pack',
    'bon_j': 'Piggy Pal',
    'bon_k': 'Autumn Breeze Pack',
    'bon_l': 'Chonky Seal Pack',
    'bon_m': 'Giftmas Bunny Pack',
    'bon_n': 'Giftmas Hedgehog Pack',
    'bon_o': 'Giftmas Panda Pack',
    'bon_p': "Santa's Little Helper Pack",
    'bon_q': 'The Robot Pack',
    'bon_r': 'Glimbo Pack',
    'bon_s': 'Heavy Armor Pack',
    'bon_t': 'Vanillie Pack',
    'bon_u': 'Potluck Pack',
    'bon_v': 'Eggroll Pack',
    'ban_a': 'Wicker Spirit Anniversary Pack',
    'ban_b': 'Time Traveler Pack',
    'ban_c': 'Beeg Egg Pack',
    'ban_d': 'Spooker Pack',
    'ban_e': 'Crystal Glunko Pack',
    'ban_f': 'Boaring Pack',
    'ban_g': 'Armadillo Pack',
    'ban_h': 'Coralcave Guardian Pack',
    'ban_i': 'Daydreamer Pack',
    'ban_j': 'Gelatinous Pack',
    'ban_k': 'Alpha Omega Pack',
    'ban_l': 'Imperial Power Pack',
    'ban_m': 'Pack of Magnificence',
    'ban_n': 'Halloween Pack',
    'ban_o': "Cathie's Big Day Pack",
    "ban_p": "Dig Dug Pack",
    "ban_q": "Ore Muncher Pack",
    "ban_r": "Cozy Giftmas Pack",
}

#Guild
# `GuildBonuses = function ()` in source. Last updated in v2.528.0
guild_bonuses_info = ["Guild_Gifts 194 401 +{%_chance_for_an_extra_Guild_Gift_to_be_added_to_your... 700 100 decay 100 0 0 10 40".split(" ",),"Stat_Runes 110 395 +{_Total_All_Stats 40 50 decay 50 0 2 20 60".split(" ",),"Rucksack 115 329 +{%_Total_Carry_Cap 70 50 decay 50 1 4 20 70".split(" ",),"Power_of_Pow 90 265 +{_Weapon_Power 10 50 decay 50 2 5 20 80".split(" ",),"REM_Fighting 98 201 +{%_Fight_AFK_gain_rate 10 50 decay 50 3 8 30 90".split(" ",),"Make_or_Break 98 137 +{%_Production_Rate_in_Town_Skills 30 50 decay 50 4 10 30 100".split(" ",),"Multi_Tool 160 265 +{%_Total_Skill_Efficiency 30 50 decay 50 2 5 20 80".split(" ",),"Sleepy_Skiller 167 201 +{%_Skill_AFK_gain_rate 10 50 decay 50 6 8 30 90".split(" ",),"Coin_Supercharger 167 137 +{%_Cash_for_each_world_you've_reached 20 20 decay 100 7 5 30 120".split(" ",),"Bonus_GP_for_small_guilds 194 335 +}%_GP_earned_if_your_guild_has_]_members_or_less... 200 50 decay 50 0 2 10 10".split(" ",),"Gold_Charm 284 395 +{%_Total_Drop_Rate 40 50 decay 50 0 2 20 60".split(" ",),"Star_Dazzle 270 329 +{_Star_Talent_Points 120 50 decay 50 10 4 20 70".split(" ",),"C2_Card_Spotter 238 265 +{%_Card_Drop_Rate 60 50 decay 50 11 5 20 80".split(" ",),"Bestone 232 201 +{%_Stone_Upgrade_Success_chance 16 50 decay 50 12 8 30 90".split(" ",),"Skilley_Skillet 232 137 +{%_Skill_EXP_for_all_skills 30 120 decay 200 13 5 40 150".split(" ",),"Craps 305 265 +{%_chance_to_get_an_AFK_Reroll 28 50 decay 50 11 5 20 80".split(" ",),"Anotha_One 296 201 +{%_chance_for_2x_EXP_when_claiming_AFK 26 50 decay 50 15 8 30 90".split(" ",),"Wait_A_Minute 296 137 +{%_Nothing_Yet 1 0 add 0 16 5 20 80".split(" ",),]
guild_bonuses_dict = {
    bonus[0].replace("_", " "): {
        'Image': bonus[0].lower().replace("_", "-"),
        # _: bonus[1],
        # _: bonus[2],
        'Description': bonus[3].replace("_", " "),
        'x1': int(bonus[4]),
        'x2': int(bonus[5]),
        'funcType': bonus[6],
        'Max Level': int(bonus[7]),
        # _: bonus[8],
        # _: bonus[9],
        # _: bonus[10],
        # _: bonus[11],
        'Max Value': lava_func(bonus[6], int(bonus[7]), int(bonus[4]), int(bonus[5]))
    }
    for bonus in guild_bonuses_info
}

#Family Bonuses
# `ClassAccountBonus = function` in source. Last updated in v2.528.0
family_bonus_class_tier_level_reductions = [9, 29, 69, 129]  #Character must be this high of a level to get bonuses
family_bonuses_dict = {
    #"Beginner": {'funcType': 'decay', 'x1': 0, 'x2': 0, 'Stat': '', 'PrePlus': False, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Journeyman": {'funcType': 'intervalAdd', 'x1': 1, 'x2': 5, 'Stat': 'Total Luck', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Maestro": {'funcType': 'decay', 'x1': 6, 'x2': 100, 'Stat': 'Printer Sample Rate', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[1]},
    "Voidwalker": {'funcType': 'decay', 'x1': 5, 'x2': 250, 'Stat': 'Fighting AFK Gains', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[2]},
    #"Infinilyte": {'funcType': 'decay', 'x1': 0, 'x2': 0, 'Stat': '', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    #"Rage Basics": {'funcType': 'decay', 'x1': 0, 'x2': 0, 'Stat': '', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Warrior": {'funcType': 'intervalAdd', 'x1': 1, 'x2': 5, 'Stat': 'Total Strength', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Barbarian": {'funcType': 'decay', 'x1': 25, 'x2': 100, 'Stat': 'Weapon Power', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[1]},
    "Squire": {'funcType': 'decay', 'x1': 40, 'x2': 100, 'Stat': 'Total HP', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[1]},
    "Blood Berserker": {'funcType': 'decay', 'x1': 20, 'x2': 180, 'Stat': 'Total Damage', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[2]},
    "Death Bringer": {'funcType': 'decay', 'x1': 60, 'x2': 800, 'Stat': 'Kill per Kill', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[3]},
    "Divine Knight": {'funcType': 'decay', 'x1': 50, 'x2': 150, 'Stat': 'Refinery Speed', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[2]},
    "Royal Guardian": {'funcType': 'decay', 'x1': 10, 'x2': 800, 'Stat': 'Drop Rate Multiplier', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[3]},
    #"Calm Basics": {'funcType': 'decay', 'x1': 0, 'x2': 0, 'Stat': '', 'PrePlus': False, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Archer": {'funcType': 'intervalAdd', 'x1': 1, 'x2': 5, 'Stat': 'Total Agility', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Bowman": {'funcType': 'decay', 'x1': 38, 'x2': 100, 'Stat': 'EXP when fighting monsters actively', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[1]},
    "Hunter": {'funcType': 'decay', 'x1': 30, 'x2': 100, 'Stat': 'Efficiency for all skills', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[1]},
    "Siege Breaker": {'funcType': 'decay', 'x1': 20, 'x2': 170, 'Stat': 'Faster Minimum Boat Travel Time', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[2]},
    #"Mayheim": {'funcType': 'decay', 'x1': 0, 'x2': 0, 'Stat': '', 'PrePlus': False, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Wind Walker": {'funcType': 'decayMulti', 'x1': 1.4, 'x2': 800, 'Stat': 'Coins from Mobs', 'PrePlus': False, 'PostDisplay': 'x', 'levelDiscount': family_bonus_class_tier_level_reductions[3]},
    "Beast Master": {'funcType': 'decay', 'x1': 5, 'x2': 180, 'Stat': 'All Skill AFK Gains', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[2]},
    #"Savvy Basics": {'funcType': 'decay', 'x1': 0, 'x2': 0, 'Stat': '', 'PrePlus': False, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Mage": {'funcType': 'intervalAdd', 'x1': 1, 'x2': 5, 'Stat': 'Total Wisdom', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Wizard": {'funcType': 'intervalAdd', 'x1': 1, 'x2': 6, 'Stat': 'Star Talent Points', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[1]},
    "Shaman": {'funcType': 'decayMulti', 'x1': 0.4, 'x2': 100, 'Stat': 'Higher Bonuses from Golden Foods', 'PrePlus': False, 'PostDisplay': 'x', 'levelDiscount': family_bonus_class_tier_level_reductions[1]},
    "Elemental Sorcerer": {'funcType': 'decay', 'x1': 20, 'x2': 350, 'Stat': 'Lv For All Talents Above Lv 1', 'PrePlus': True, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[2]},
    #"Spiritual Monk": {'funcType': 'decay', 'x1': 0, 'x2': 0, 'Stat': '', 'PrePlus': False, 'PostDisplay': '', 'levelDiscount': family_bonus_class_tier_level_reductions[0]},
    "Bubonic Conjuror": {'funcType': 'decay', 'x1': 5, 'x2': 180, 'Stat': 'All Stat. STR, AGI, WIS, LUK.', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[2]},
    "Arcane Cultist": {'funcType': 'decay', 'x1': 12, 'x2': 800, 'Stat': 'Total Damage Multiplier', 'PrePlus': True, 'PostDisplay': '%', 'levelDiscount': family_bonus_class_tier_level_reductions[3]},
}
esFamilyBonusBreakpointsList = [0, 88, 108, 131, 157, 186, 219, 258, 303, 356, 419, 497, 594, 719, 885, 1118, 1468, 2049, 3210, 6681, 1272447]
arbitrary_es_family_goal = esFamilyBonusBreakpointsList[15]  #1118 fairly feasible, 1468 feels too tough atm. Last updated in v2.46 Nov 29
def getNextESFamilyBreakpoint(currentLevel: int) -> int:
    result = -1
    for requirement in esFamilyBonusBreakpointsList:
        try:
            if currentLevel >= requirement:
                result += 1
            else:
                break
        except:
            continue
    try:
        return esFamilyBonusBreakpointsList[result + 1]
    except:
        return esFamilyBonusBreakpointsList[-1]


achievement_categories = [
    'EZ Access',  #'Free Teleports',
    'Monster Respawn', 'Recipes', 'Dungeon RNG Items', 'Other Nice Rewards']
# `RegAchieves = function` in source. Last updated in v2.528.0
achievements_list = [["Learn_2_Forge","1","Get_the_mining_certificate_from_Glumlee.","*STEAM_EXCLUSIVE_&*10_gems_&*1hr_time_candy","0",],["Another_Me!","1","Create_a_2nd_character._Trust_me,_you_wanna_do_this_ASAP.","*STEAM_EXCLUSIVE_&*8_gems","0",],["Sleepy_Gamer","1","Claim_100+_hours_of_AFK_rewards.","*STEAM_EXCLUSIVE_&*5_gems_&*1hr_time_candy","0",],["Classy!","1","Choose_one_of_the_3_starting_classes_from_Promotheus.","*STEAM_EXCLUSIVE_&*18_gems_&*2hr_time_candy","0",],["Hitting_the_Mark","1","Chop_15_yellow_sections_in_a_row_during_the_Choppin'_Minigame.","{5%_Chopping_EXP_for_&all_character","0",],["Learn_2_Entertain","1","Get_the_golden_jam_from_the_Picnic_Stowaway.","*STEAM_EXCLUSIVE_&*15_gems_&*2hr_time_candy","0",],["5_'hunned_Copper","1","Have_a_stack_of_exactly_500_Copper_Ore_in_your_Storage_Chest.","*RNG_Item_unlock","0",],["Rookie_Player","1","Reach_level_20_on_any_character.","*STEAM_EXCLUSIVE_&*8_gems","0",],["1.5_Ki'log'grams","1","Have_a_stack_of_exactly_1500_Oak_Logs_in_your_Storage_Chest.","*RNG_Item_unlock","0",],["Small_Savings","1","Save_up_10000_coins.","*STEAM_EXCLUSIVE_&*8_gems","0",],["Copper_Quipment","1","Equip_the_Copper_Helmet_and_Copper_Platebody","*RNG_Item_unlock","0",],["The_Sculpture_Within","1","Buy_the_Sculpting_Tools_from_the_Blunder_Hills_town_shop","*STEAM_EXCLUSIVE_&*10_gems","0",],["Card_Collector","1","Collect_10_unique_cards._They_drop_randomly_from_monsters!","*STEAM_EXCLUSIVE_&*8_gems_","0",],["Do_What_You're_Told","1","Complete_25_unique_quests._Unique_here_means_different,_not_interesting_btw_lol","*STEAM_EXCLUSIVE_&*8_gems","0",],["Learn_2_Translate","1","Get_the_scouting_report_from_Stiltzcho,_the_friendly_jungle_leaf","*STEAM_EXCLUSIVE_&*20_gems_&*2_'2hr_time_candy'","0",],["Wode_Together","250","Defeat_250_Wode_Boards_with_at_least_1_other_party_member","*RNG_Item_unlock","0",],["2_Tons_of_Iron","1","Have_a_stack_of_exactly_2,000_Iron_Ore_in_your_Storage_Chest.","*RNG_Item_unlock","0",],["Giga_Decimation","1","Defeat_all_Giga_Frogs_before_any_respawn.","*Encroaching_Forest_BG_&for_Title_Screen","0",],["Shut_it_Poochy","1","Defeat_Amarok,_the_stone_golem_wolf_of_the_Encroaching_Forest.","*RNG_Item_unlock","0",],["Average_Player","1","Reach_level_40_on_any_character","*STEAM_EXCLUSIVE_&*12_gems","0",],["Slimeicidal_Endeavor","1","Defeat_25,000_slimes_in_total._This_counts_kills_from_all_your_characters!","*Jungle_Background_&for_Title_Screen","0",],["Right_to_Bear_Iron","1","Equip_an_Iron_Helmet,_Iron_Chestplate,_Iron_Pants,_and_one_Iron_Tool.","*RNG_Item_unlock","0",],["5-6_Pick_up_Sticks","1","Have_a_stack_of_exactly_20,000_Sticks_in_your_Storage_Chest.","*Tree_Interior_BG_&for_Title_Screen","0",],["20_Bundles_of_Jungle","1","Have_a_stack_of_exactly_20,000_Forest_Fibers_in_your_Storage_Chest.","*RNG_Item_unlock","0",],["Colosseum_Contender","1","Get_a_score_of_25,000_or_more_in_the_Dewdrop_Colosseum.","*RNG_Item_unlock","0",],["Crystal_Beatdown","1","Defeat_a_Crystal_monster,_who_have_a_1_in_2000_chance_of_spawning_when_a_monster_dies.","*STEAM_EXCLUSIVE_&*8_gems_&*2_'1hr_time_candy'","0",],["Ten_Trips_of_Gold","1","Have_a_stack_of_exactly_30,000_Gold_Ore_in_your_Storage_Chest.","*Mining_Cave_Background_&for_Title_Screen","0",],["Minecart_Maniac","1","Slam_on_a_yellow_ore_vein_in_the_Mining_Minigame,_which_gives_3_points!","{5%_Mining_EXP_Bonus_&for_all_characters","0",],["Spike_Minigame_Master","1","Get_a_score_of_13_in_the_spike_minigame._Remember_to_say_'If_u_love_me_let_me_go'","*STEAM_EXCLUSIVE_&*20_gems_&*4hr_Time_Candy","0",],["Anvil_Expansion","1","Craft_the_anvil_expander,_and_unlock_a_new_tab_of_item_recipes!","*STEAM_EXCLUSIVE_&*10_gems","0",],["Steppin'_on_the_Rats","500","Defeat_500_Rats_with_at_least_1_other_party_member","*Sewers_BG","0",],["Tree_Top_Dropout","1","Reach_the_top_of_the_Giant_Tree_in_Blunder_Hills","*STEAM_EXCLUSIVE_&*15_gems","0",],["Naked_and_Unafraid","1","Enter_the_Sewers_with_no_equipment_or_weapon,_and_defeat_a_sewer_poop._Don't_want_to_get_your_stuff_dirty!","*RNG_item_unlock","0",],["House_Flipper","1","Defeat_Baba_Yaga_in_under_25_seconds_after_they_spawn_in_the_Birch_Enclave","RNG_Item_unlock","0",],["Platinum_200G","1","Have_a_stack_of_exactly_200,000_Platinum_Ore_in_your_Storage_Chest.","*W1_Boss_Key_EZ-Access","0",],["Guild_Member","1","Claim_500_GP_for_your_guild.","*STEAM_EXCLUSIVE_&*14_gems","0",],["Boss_Buster","1","Defeat_both_minibosses_in_Blunder_Hills","*STEAM_EXCLUSIVE_&*15_gems","0",],["Nutty_Crafter","42","Craft_42_golden_peanuts,_whatever_those_might_be!","{5%_Gold_Food_Bonus_&for_all_characters","0",],["Minecart_Master","1","Get_a_score_of_103+_in_the_Mining_Minigame,_beating_the_developers_highscore!","*STEAM_EXCLUSIVE_&*25_gems_&*2_'4hr_time_candy'","0",],["Choppin'_to_the_Beat","1","Get_a_score_of_141+_in_the_Choppin'_Minigame,_beating_the_developers_highscore!","*STEAM_EXCLUSIVE_&*25_gems_&*4hr_time_candy","0",],["Decked_Out_in_Gold","1","Equip_Golden_Helmet,_Chestplate,_Pants,_Shoes,_two_Golden_tools,_and_the_Defenders_Dignity_ring.","*{3%_Arcade_balls/hr","0",],["Nice_Fur_Suit","1","Equip_all_4_pieces_of_Amarok_armor.","*Forest_Villa_Teleport","0",],["Half_a_Mill-log","1","Have_a_stack_of_exactly_500,000_Veiny_Logs_in_your_Storage_Chest.","*W1_Colosseum_EZ-Access_&*W1_Shops_EZ-Access","0",],["Bad_Doggy!","1","Defeat_Chaotic_Amarok.","*STEAM_EXCLUSIVE_&*25_gems_&*2_'2hr_time_candy'","0",],["Two-Time_Savior","2","Equip_the_Blunder_Hero_Trophy,_while_also_having_another_in_your_inventory.","{5%_Faster_Respawn_for_&all_Blunder_Hills_mobs","0",],["Million_Null_'n_Void","1","Have_a_stack_of_exactly_1,000,000_Void_Ore_in_your_Storage_Chest.","*Deep_Mining_Teleport","0",],["Lucky_7s","1","SECRET_ACHIEVEMENT_------------------------_Punch_a_monster,_win_the_Jackpot!_Well,_hypothetically...","*{1%_Arcade_balls/hr_&*15_Gems_&*7_'1hr_time_candy'","0",],["What_a_View!","1","SECRET_ACHIEVEMENT_------------------------_Climb_the_2nd_tallest_tree_in_all_of_Blunder_Hills,_and_say_'Great_view,_1_star'","*{1%_Arcade_balls/hr","0",],["Cavernous_Nook","1","SECRET_ACHIEVEMENT_------------------------_Find_the_SECRET_mining_area!","*Nothing!","0",],["Seriousleaf-ast!","1","SECRET_ACHIEVEMENT_------------------------_Score_a_point_in_the_Choppin'_Minigame_while_the_leaf_is_zooming_at_hyperspeed","*{1%_Arcade_balls/hr","0",],["Peanut_Pioneer","1","SECRET_ACHIEVEMENT_------------------------_Talk_to_the_jungle_bush,_join_the_club...","*STEAM_EXCLUSIVE_&*25_gems_&*2_'2hr_time_candy'","0",],["Meel_Time!","1","SECRET_ACHIEVEMENT_------------------------_Shake_it!_To_the_left,_to_the_left!_Oh_yea!!!","*STEAM_EXCLUSIVE_&*25_gems","0",],["Pro_Gamer_Move","1","SECRET_ACHIEVEMENT_------------------------_Keep_the_oil._Precious,_precious_oil...","*STEAM_EXCLUSIVE_&*10_gems_&*1hr_time_candy","0",],["Meet_the_Dev","1","SECRET_ACHIEVEMENT_------------------------_I_heard_he's_12_feet_tall_and_can_spawn_bosses_just_by_talking...","*STEAM_EXCLUSIVE_&*40_gems_&*4_'2hr_time_candy'","0",],["Heyo!","1","Say_'Hi'_to_250_different_people_without_closing_the_game.","*5_'Tab_1'_Talent_Pts_&*{1%_Arcade_balls/hr","0",],["Anothervil_Expansion","1","Craft_the_Anvil_III_expander._More_things_to_craft,_hooray!","*STEAM_EXCLUSIVE_&*30_gems","0",],["Based_Roots","20","Reach_The_Roots,_which_is_the_map_below_the_Sticks_monsters_in_the_Giant_Tree","*Acorn_Hat_Recipe","0",],["Dungeon_Pinch","1","Deal_100_or_more_damage_in_a_single_hit_in_any_party_dungeon.","*{1%_Class_EXP_bonus_&for_all_characters","0",],["Big_Frog_Angry","1","Defeat_Grandfrogger_on_his_1st_Difficulty.","*{2%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Big_Frog_Furious","1","Defeat_Grandfrogger_on_his_2nd_Difficulty.","*{3%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Big_Frog_Big_Sad","1","Defeat_Grandfrogger_on_his_3rd_Difficulty.","*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["2_minute_meal","1","Spawn_Grandfrogger_within_2_minutes_of_entering_the_dungeon.","*{3%_Class_EXP_bonus_&for_all_characters","0",],["Big_Frog_Big_Mad","1","Defeat_Grandfrogger_on_his_4th_Difficulty,_and_avoid_becoming_one_with_the_soup...","*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["Down_by_the_Desert","1","Reach_world_2!","*STEAM_EXCLUSIVE_&*18_gems","0",],["Elite_Player","1","Reach_level_60_on_any_character","*STEAM_EXCLUSIVE_&*16_gems","0",],["Retirement_Fund","1","Save_up_1,000,000_coins,_also_known_as_1_Platinum_coin!","*STEAM_EXCLUSIVE_&*15_gems","0",],["More_and_More_Me!","1","Create_your_4th_character,_who_will_never_appreciate_the_struggle_your_first_3_characters_had.","*STEAM_EXCLUSIVE_&*16_gems","0",],["Golden_Fly","1","Pass_through_the_small_golden_hoop_in_the_Catching_Minigame._It's_worth_3_points!","*{5%_Catching_&Efficiency","0",],["Hammer_Bub","1","Level_up_the_'Hammer_Hammer'_Alchemy_bubble_to_Lv._10","*RNG_item_unlock","0",],["Wassup_Yo!","1","Say_'Hi'_to_100_unique_people_without_closing_the_game_or_changing_Servers.","*2_'Tab_2'_Talent_Pts_&*{2%_Arcade_balls/hr","0",],["Gold_School","1","Have_a_stack_of_exactly_1500_Goldfish_in_your_Storage_Chest.","*{1%_Arcade_balls/hr","0",],["Buzz_Buzz","1","Have_a_stack_of_exactly_2500_Flies_in_your_Storage_Chest.","*3_'Tab_2'_Talent_Pts","0",],["Careful,_it's_Sharp!","1","Have_a_stack_of_exactly_15_Glass_Shards_in_your_Storage_Chest.","*RNG_item_unlock","0",],["Hybernation","1","Leave_one_of_your_players_AFK_for_an_entire_week,_which_is_168_hours!_Anything_more_counts_too!","*{3%_Arcade_balls/hr_&*Good_nights_sleep","0",],["Vial_Noob","1","Get_3_vials_to_Lv._4,_which_are_the_green_ones","*RNG_item_unlock","0",],["Specializational!","2","Choose_a_subclass_for_two_of_your_characters.","*RNG_item_unlock","0",],["Obols_Oh_Boy!","1","Have_10_Silver_Obols_equipped_at_once._The_Family_tab_counts_here!","{2%_Arcade_balls/hr","0",],["Well_Learned","1","Get_a_lv_92_or_higher_Star_Book_from_Alchemy!_The_1st_one,_specifically.","*RNG_item_unlock","0",],["B-o-B_to_Help","1","Complete_75_unique_quests_on_a_single_character._I'm_not_sure_what_B-o-B_stands_for_either...","*STEAM_EXCLUSIVE_&*16_gems","0",],["Card_Enthusiast","1","Collect_30_unique_cards._If_u_wanna_trade,_I_got_some_spare_Amarok_cards!","*STEAM_EXCLUSIVE_&*16_gems","0",],["Efaunt_Trumped","1","Defeat_Efaunt,_the_Mummified_Elephant_God._He_will_remember_you_doing_this.","*RNG_item_unlock","0",],["Fishing_Finesse","1","Get_a_score_of_67+_in_the_Fishing_Minigame,_beating_the_developers_highscore!","*STEAM_EXCLUSIVE_&*25_gems_&*2_'4hr_time_candy'","0",],["Catching_Coronation","1","Get_a_score_of_128+_in_the_Catching_Minigame,_beating_the_developers_highscore!","*STEAM_EXCLUSIVE_&*25_gems_&*4hr_time_candy","0",],["Crystal_Superslam","1","Defeat_100_Crystal_Mobs._This_could_go_a_couple_rounds...","*STEAM_EXCLUSIVE_&*20_gems_&*2_'2hr_time_candy'","0",],["Slumbering_Gamer","1","Claim_2000+_hours_of_AFK_progress_across_all_characters._So_lazy!","*STEAM_EXCLUSIVE_&*12_gems_&*'12hr_time_candy'","0",],["My_First_Trophy!","1","Equip_any_trophy,_other_than_the_limited_edition_ones_which_don't_count_lol.","*STEAM_EXCLUSIVE_&*25_gems_&*'4hr_time_candy'","0",],["A_Fish_Too_Far","1000","Catch_a_total_of_1000_fish_across_all_Fishing_Minigame_plays.","*Beach_Background_&for_Title_Screen","0",],["Rat-a-tat-tat","1","Level_up_the_'FMJ'_Alchemy_bubble_to_Lv._30","*RNG_item_unlock","0",],["Pillars_of_Sand","1","Defeat_250,000_Sandy_Pots_combined_across_all_characters._Forget_the_Pillars_of_Salt_though.","*Desert_Oasis_BG_&for_Title_Screen","0",],["Vial_Connoisseur","1","Get_6_vials_to_Lv._7,_which_are_the_pink_ones","*RNG_item_unlock","0",],["Coarse_Cards","1","Level_up_cards_for_Mafioso,_Sandcastle,_Pincermin,_and_Mashed_Potato,_all_up_to_1_star.","*Coarse_Mountains_BG_&for_Title_Screen","0",],["Trial_by_Time","1","Run_from_Town_to_Efaunt's_Tomb_in_under_2_minutes._No_teleporting_using_the_World_Map.","*{2%_Arcade_balls/hr","0",],["Golden_Obolden!","1","Have_15_Golden_Obols_equipped_at_once._The_Family_tab_counts_here!","{20%_Obol_Fragments_&gained_when_trashing_&obols","0",],["Monocle_No_More","1","Defeat_160_Sand_Giants_within_10_minutes_of_entering_the_map._Auto_must_be_off.","*Twilight_Desert_BG_&for_Title_Screen","0",],["Jellyfish_Jelly","1","Have_a_stack_of_exactly_6000_Jellyfish_in_your_Storage_Chest._I_heard_their_Jelly_goes_good_with_burgers_btw.","*RNG_item_unlock","0",],["Super_Cereal","1","Have_a_stack_of_exactly_50,000_Sentient_Cereal_in_your_Storage_Chest.","*W2_Colosseum_EZ-Access_&*W2_Shops_EZ-Access","0",],["Sweet_Victory","1","Get_a_Score_of_200,000_or_more_in_the_Sandstone_Colosseum","*{2%_Arcade_balls/hr","0",],["Ink_Blot","101","Use_101_silver_pens_in_the_Post_Office","20%_chance_to_keep_&silver_pens_after_&using_one","0",],["Demon_Demolisher","1","Defeat_the_big_hourglass_and_the_toilet_paper_guy!","*STEAM_EXCLUSIVE_&*25_gems","0",],["Dumbo_Destroyer","1","Defeat_Chaotic_Efaunt._Look_out_for_the_kick,_kapow!","*STEAM_EXCLUSIVE_&*35_gems_&*2_'2hr_time_candy'","0",],["Threadin'_the_Needle","1","Pass_through_the_teenie_tiny_Lava_hoop_in_the_Catching_Minigame._It_only_appears_if_you_go_through_25_hoops_in_a_row!","{5%_catching_EXP_for_&all_characters","0",],["S-M-R-T","1","Level_up_the_'Smarty_Boi'_Alchemy_bubble_to_Lv._50","-10%_Bubble_upgrading_&costs","0",],["Two_Desserts!","2","Have_the_YumYum_Sheriff_trophy_equipped,_while_also_having_another_in_your_inventory.","{5%_faster_respawn_for_&YumYum_Desert_Monsters","0",],["Nuget_Nightmare","1","Kill_Crabbycakes_manually,_without_Auto_on,_until_one_drops_a_Nuget_Cake._Good_luck...","*Nuget_Cake_Hat_Recipe","0",],["Bigtime_Bloacher","1","Have_a_stack_of_exactly_100,000_Bloaches_in_your_Storage_Chest.","*RNG_item_unlock","0",],["Vial_Junkee","1","Get_10_vials_to_Lv._9,_which_are_the_hyperlight_Orange_ones._Stop_focusing_so_much_on_vials,_it's_not_healthy!","{20%_Sigil_Charging_&Speed","0",],["Fruit_Salad","1","Have_a_stack_of_exactly_1,000,000_Fruit_Flies_in_your_Storage_Chest.","{5%_catching_speed_&for_all_characters","0",],["Your_Skin,_My_Skin","1","Wear_the_Efaunt_helmet,_Ribcage,_Hipillium,_and_Ankles._Also_have_1_Efaunt_Obol_equipped.","*Djonnuttown_Teleport","0",],["WAAAAAAAHH!","1","SECRET_ACHIEVEMENT_------------------------_Complete_all_available_Treasure_Hunts!_You_can_find_them_on_Youtube,_just_search_for_it!","*{3%_Arcade_balls/hr","0",],["Bobjoepicklejar","1","SECRET_ACHIEVEMENT_------------------------_Pickles_belong_in_containers,_after_all!","*{1%_Arcade_balls/hr","0",],["Fish_Aint_Biting","1","SECRET_ACHIEVEMENT_------------------------_I'm_tellin'_ya,_the_fish_ain't_bitin'_today_gosh_darn_it!","{5%_Fishing_Exp_for_&all_characters","0",],["Skill_Master","1","SECRET_ACHIEVEMENT_------------------------_Goldric's_bag_of_peanuts_may_be_nearly_empty,_but_even_just_one_peanut_is_enough_for_some...","*W2_Boss_Key_EZ-Access","0",],["Tomb_Raider","1","Defeat_Snakenhotep_on_his_1st_Difficulty.","*{2%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Tomb_Defiler","1","Defeat_Snakenhotep_on_his_2nd_Difficulty.","*{3%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Tomb_Completionist","1","Defeat_Snakenhotep_on_his_3rd_Difficulty.","*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Wazzzzam!","125","Wazam_125_rooms_in_Snakenhotep's_Dungeon_by_performing_exceptionally_well_in_a_room.","*{6%_Multikill_bonus_&for_all_characters","0",],["Just_Passing_By","30","Pass_30_rooms_in_Snakenhotep's_Dungeon_by_doing_the_thingy_the_room_says_to_do.","*{2%_Multikill_bonus_&for_all_characters","0",],["Dungeon_Slap","1","Deal_1000_or_more_damage_in_a_single_hit_within_any_Dungeon.","*{2%_Class_EXP_bonus_&for_all_characters","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["Snowy_Wonderland","1","Reach_World_3,_the_coolest_world_in_the_game!","*STEAM_EXCLUSIVE_&*25_gems","0",],["Veteran_Gamer","1","Reach_level_80_on_any_character._I'm_glad_you're_enjoying_the_game,_hope_you_get_to_Lv._100!","*STEAM_EXCLUSIVE_&*20_gems","0",],["A_Family_of_Me!","1","Create_your_8th_character,_who_will_never_get_the_love_you_gave_to_your_earlier_characters_when_making_new_ones_was_still_special.","*STEAM_EXCLUSIVE_&*20_gems","0",],["Croakin'_Froge","1","Have_a_stack_of_exactly_250_Doge_-I_mean_froge-_critters_in_your_Storage_Chest.","*RNG_item_unlock","0",],["Sad_Souls","1","Have_a_stack_of_exactly_1,000_Forest_Souls_in_your_Storage_Chest.","*{1%_Arcade_balls/hr","0",],["Checkout_Takeout","1000","Checkout_a_total_of_1000_talent_books_from_the_Talent_Book_Library","*{5_Book_Max_LV_&*{30%_Library_charge_&rate","0",],["Yawning_Cogs","1","Have_4_unclaimed_Yellow_Cogs_during_any_single_moment_in_time,_apart_from_March_16,_2022_at_3.07pm","*{2%_Arcade_balls/hr","0",],["Blunder_Skull","1","Get_a_Copper_Skull_or_higher_on_every_Blunder_Hills_monster_in_the_Deathnote.","*RNG_item_unlock","0",],["Too_Cute_To_Live","1","You're_gonna_kill_all_them_lil'_poofs?_You_monster..._well,_at_least_make_it_quick,_like_20s_or_less_after_entering_the_map.","*{5%_Total_Multikill_&on_all_monsters","0",],["Big_Mobs_Eek","5","Defeat_5_Giant_Monsters._Giants_only_spawn_IF_you_equip_the_Titan_Tachion_prayer,_unlocked_by_beating_wave_10_of_Waka_Tower_Defence_(world_2)","*STEAM_EXCLUSIVE_&*15_gems_&*2_'2hr_time_candy'","0",],["Powdered_Neutronium","1","Rank_up_the_Explosive_Combustion_refinery_chamber_to_Rank_2.","*STEAM_EXCLUSIVE_&*15_gems_&*3_'2hr_time_candy'","0",],["Soulslike","1","Have_4_Prayers_in_your_Prayer_Rock_thingy._You_get_Prayers_by_placing_these_wizard_dudes_into_towers_and_stuff_and_kickin'_butt!","*{2%_Arcade_balls/hr","0",],["Good_Times_Roll","1","Beat_wave_50_in_Glublin_Gorefest_using_ONLY_Boulder_Roller_wizards._No_freeze,_no_confetti,_just_boulder.","*RNG_item_unlock","0",],["Cog_in_the_System","1","Have_20_Grey_Cogs_placed_on_the_board_at_once._Not_sure_why_this_is_an_achievement,_cogs_are_boring.","*{5%_Build_Speed_&in_Construction","0",],["I_Create...","1","Upgrade_buildings_in_construction_a_total_of_50_times._Any_buildings,_utilities,_wizards,_shrines,_they_all_count!","*{1%_Arcade_balls/hr","0",],["I_Sawed...","1","Upgrade_buildings_in_construction_a_total_of_250_times.","*RNG_item_unlock","0",],["Hairy_Ice_Comb","3000","Manually_loot_1000_floof_poofs,_then_1000_melty_cubes,_then_1000_moustache_combs._So_3000_in_total!","*Frosty_Peaks_BG_&for_Title_Screen","0",],["Giant_Slayer","25","Defeat_5_Giant_Mobs_of_each_type;_Bloque,_Mamooth,_Snowman,_Penguin,_then_Thermister,_IN_THAT_ORDER._So_25_in_total!.","*Tundra_Outback_BG_&for_Title_Screen","0",],["Saharan_Skull","1","Get_a_Golden_Skull_or_higher_on_every_YumYum_Desert_monster_in_the_Deathnote.","*{1%_Printer_Sample_&Rate","0",],["Fat_Souls","1","Have_a_stack_of_exactly_10,000_Dune_Souls_in_your_Storage_Chest.","*Start_with_{15_&more_points_in_Worship_&Tower_Defence","0",],["Borrowed_Pens","1","Remember_all_those_pens_you_lent_out_in_school_and_never_got_back?_You've_got_13_seconds_to_vent_your_anger_on_every_penguin_mob!","*{3%_Arcade_balls/hr","0",],["Large_Fortune","1","Save_up_100,000,000_coins._But_remember,_as_far_as_the_idleon_government_knows,_none_of_those_coins_came_from_a_taxable_income_wink_wink.","*STEAM_EXCLUSIVE_&*25_gems","0",],["Sqeakin'_Mousey","1","Have_a_stack_of_exactly_60,000_Mouseys_in_your_Storage_Chest._Imagine_the_noise_in_that_chest_of_yours..._or_even_the_smell,_ugh.","*Hunters_Grove_BG_&for_Title_Screen","0",],["Geared_for_Success","1","Have_40_Yellow_Cogs_placed_on_the_board_at_once._Alright_now_I_see_how_this_is_achievement_worthy,_cogs_are_kinda_neat.","*{5%_Construction_EXP_&gain","0",],["Guild_Higher-Up","1","Contribute_3,000_GP_to_your_guild,_putting_you_above_the_other_guild_members_who_only_have_the_500_GP_Achievment!","*STEAM_EXCLUSIVE_&*22_gems","0",],["Legendary_Gamer","1","Reach_level_100_on_any_character!_Just_4_more_digits_and_you'd_have_a_phone_number!","*STEAM_EXCLUSIVE_&*23_gems","0",],["Entangled_Compounds","1","Rank_up_the_Spontaneous_Combustion_refinery_chamber_to_Rank_3.","*{5_'Tab_3'_Talent_Pts","0",],["There_Can_Be_Only_1","1","Beat_wave_50_of_Wakawaka_War_without_using_more_than_1_of_any_specific_tower._Can't_have_2_pulsers,_or_2_frozones!","*STEAM_EXCLUSIVE_&*25_gems_&*3_'12hr_time_candy'","0",],["Blurple_Skull","1","Get_a_Dementia_Skull_or_higher_on_every_Frostbite_Tundra_monster_in_the_Deathnote.","*STEAM_EXCLUSIVE_&*30_gems_&*5_'72hr_time_candy'","0",],["Souped_Up_Salts","1","Rank_up_the_Redox_Combustion_refinery_chamber_to_Rank_10.","*RNG_item_unlock","0",],["I_Constructed!","1","Upgrade_buildings_in_construction_a_total_of_900_times.","*{10_'Tab_3'_Talent_Pts","0",],["Cogs_Be_Waitin'","1","Have_16_unclaimed_Grey_Cogs_at_once._Jeez,_I'm_glad_anthropomorphic_cogs_aren't_real.","*{4%_Arcade_balls/hr","0",],["Simpin'_for_NPC's","1","Complete_150_unique_quests_on_a_single_character._Apparently_people_find_'simp'_offensive,_and_I'm_kinda_offended_by_that...","*STEAM_EXCLUSIVE_&*24_gems","0",],["Top_Cogs","1","78_Cogs._All_purple_cogs._Did_I_say_cogs_are_great?_I_think_cogs_are_great._Cog_cog_cog!","*W3_Boss_Key_EZ-Access","0",],["Card_Dude","1","Collect_120_unique_cards._Not_sure_why_something_as_mundane_as_'dude'_is_the_descriptor_here,_don't_read_too_much_into_it.","*STEAM_EXCLUSIVE_&*24_gems","0",],["Crystal_Champ","1","Defeat_2000_crystal_mobs._You_must've_watched_a_whole_lotta_Dev_Streams_to_get_this!","*STEAM_EXCLUSIVE_&*30_gems_&*12hr_time_candy","0",],["Smirky_Souls","1","Have_a_stack_of_exactly_250,000_Rooted_Souls_in_your_Storage_Chest.","*RNG_item_unlock","0",],["Comatosed_Gamer","1","Claim_30,000+_Hrs_of_AFK_gains._Thats_two_years,_woah!","*STEAM_EXCLUSIVE_&*25_gems_&*24hr_time_candy","0",],["Knock_on_Wood","1","Beat_wave_50_of_Acorn_Assault_with_just_4_towers_active._Place_down_a_5th_tower_at_any_time,_and_it_wont_count!","*{3%_Arcade_balls/hr","0",],["The_Goose_is_Loose","1","Have_a_HONK_of_exactly_1,000,000_Honkers_in_your_HONK_Chest._HONKHONKHONK_HOOOONK!!!","*HONK_Hat_Recipe","0",],["Sepia_Vision","1","Have_a_stack_of_exactly_500_Black_Lenses_in_your_Storage_Chest._Better_complete_this_before_I_make_it_1,000!","*Crystal_Caverns_BG_&for_Title_Screen","0",],["Rattle_them_Bones","1","Defeat_every_Bloodbone_in_just_12_seconds_after_entering_the_map._Wow,_wild.","*Pristalle_Lake_BG_&for_Title_Screen","0",],["A_Most_Nice_Sale","1","SECRET_ACHIEVEMENT_------------------------_You_SOLD_gems_to_the_World_3_town_store...?_All_at_once?_How_many...?_Nice.","*STEAM_EXCLUSIVE_&*1_gem_&*1_'24hr_time_candy'","0",],["Cool_Score!","1","Get_a_Score_of_2,500,000_or_more_in_the_Chillsnap_Colosseum","*W3_Colosseum_EZ-Access_&*W3_Shops_EZ-Access","0",],["Dungeon_Wallop","1","Deal_25000_or_more_damage_in_a_single_hit_within_any_Dungeon.","*{4%_Crit_Chance_Bonus_&for_all_characters_&outside_of_dungeon","0",],["Boss_Defeated","1","Defeat_Glaciaxus_on_its_1st_difficulty","*{2%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Manager_Defeated","1","Defeat_Glaciaxus_on_its_2nd_difficulty","*{3%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Kingpin_Defeated","1","Defeat_Glaciaxus_on_its_3rd_difficulty","*{5%_Total_DMG_for_all_&characters_outside_&of_dungeons","0",],["Capitalist_Win","1000","Complete_1000_jobs_within_the_Glacial_Basement_dungeon.","*{5%_Class_EXP_for_all_&characters_outside_&of_dungeons","0",],["Equinox_Visitor","1","Find_the_Equinox_Mirror_drop_from_Bloodbones,_a_1_in_1000_drop,_and_use_it_to_visit_the_Equinox_Valley.","*{4%_Total_DMG_for_all_&characters","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["FILLERZZZ_ACH","20","-","*STEAM_EXCLUSIVE_&*30_gems_&*Item3","0",],["Milky_Wayfarer","1","Reach_World_4,_the_purple_one_with_outer_space_stuff!","*STEAM_EXCLUSIVE_&*RNG_item_unlock_&*Some_Gems_and_Candy","0",],["Channel_Surfing","1","Have_a_stack_of_exactly_75,000_TV_remotes_in_your_Storage_Chest.","*Nebula_BG_&for_Title_Screen","0",],["Bottle_Capital","1","Have_a_stack_of_exactly_800,000_Bottle_Caps_in_your_Storage_Chest.","*{10_Star_Tab_&Talent_Pts","0",],["Too_Many_Tentacles","1","Have_a_stack_of_exactly_10,000,000_Wriggly_Balls_in_your_Storage_Chest._Green_Stack_bro!","*{3%_Arcade_balls/hr","0",],["Mythical_Gamer","1","Reach_level_125_on_any_character!_This_used_to_be_a_HUGE_deal,_now_it's_just_a_big_deal.","*STEAM_EXCLUSIVE_&*30_gems","0",],["Matrix_Wickermen","8760","Accumulate_8760_hours,_or_an_entire_year,_of_Lab_AFK_time_across_all_players.","*RNG_item_unlock","0",],["Bland_Dish","1","SECRET_ACHIEVEMENT_------------------------_What_exactly_were_you_expecting_to_cook,_an_invisible_meal?","{6_Tab_1_&Talent_Pts","0",],["Lv._5_Nothing","1","SECRET_ACHIEVEMENT_------------------------_Ah,_I_see_you_enjoy_reading_upgrade_flavor_text_as_well!","*STEAM_EXCLUSIVE_&*30_gems_&*2_'12hr_time_candy'","0",],["I_Like_This_Mob","1","Get_a_Breedability_III_heart_on_at_least_2_Mobs_within_the_nest.","Mob_Breedability_&multiplier_goes_up_&1.20x_faster","0",],["I_LOVE_These_Mobs","1","Get_a_Breedability_VII_heart_on_at_least_15_Mobs_within_the_nest.","{10_Tab_3_&Talent_Pts","0",],["Shiny_Shells","1","Have_6_bronze_(or_rarer)_eggs_in_your_nest_at_the_same_time,_waiting_to_be_hatched!","{10%_Faster_Egg_&Incubator_Speed","0",],["Gilded_Shells","1","Have_12_gold_(or_rarer)_eggs_in_your_nest_at_the_same_time,_waiting_to_be_hatched!","Eggs_increase_in_&rarity_1.10x_more_&often","0",],["Barley_Lost","1","Fail_a_Mob_battle_with_the_enemy_team_having_only_5%_HP_or_less._Wait,_it's_spelled_HOW???","{5%_Mob_Fight_&Damage","0",],["Mobless","1","Trash_a_total_of_2500_Mobs._How_could_you_be_so_heartless,_so_cold...","*STEAM_EXCLUSIVE_&*50_gems_&*1_'72hr_time_candy'","0",],["Cabbage_Patch","1","Have_5_kitchens_all_cooking_cabbages_at_the_same_time._Remember_gamers,_eat_your_vegetables,_they_ain't_so_bad!","{10%_Meal_Cooking_&Speed","0",],["Le_Pretzel_Bleu","1","Have_8_kitchens_all_cooking_Pretzels_at_the_same_time._Don't_get_it_twisted,_them_pretzels_are_the_real_deal.","{20%_Meal_Cooking_&Speed","0",],["Michelin_Ranked","1","Upgrade_any_kitchen_stat_to_Lv._300,_giving_you_an_elite_crown_over_the_upgrade_bars,_thus_resulting_in_dopamine.","*RNG_item_unlock","0",],["WOAH_That's_Fast","1","Have_a_speed_of_'Too_Fast'_displayed_while_cooking_an_Eggplant._No_this_is_not_a_metaphor.","*{2%_Arcade_balls/hr","0",],["Stars_Among_Stars","1","Complete_all_constellations_in_the_Hyperion_Nebula._Thats_what_world_4_is_called_btw.","*Eternity_Beach_BG_&for_Title_Screen","0",],["Chippin'_Away","25","Claim_25_chips_from_the_Chip_Repository._I_was_gonna_make_this_250_chips,_but_people_from_the_future_told_me_not_to.","*{2%_Arcade_balls/hr","0",],["Hunned_Times_a_Day","10000","Claim_spices_by_any_means_10,000_times._Like,_individual_claims.","{8_Tab_2_&Talent_Pts","0",],["Good_Plate","1","Upgrade_a_meal_at_the_Dinner_Menu_to_the_point_where_it_gets_a_diamond_plate!","*RNG_item_unlock_&*W4_Shops_EZ-Access","0",],["Great_Plate","1","Upgrade_a_meal_at_the_Dinner_Menu_to_the_point_where_it_gets_a_purple_plate!","*{2%_Arcade_balls/hr","0",],["Best_Plate","1","Upgrade_a_meal_at_the_Dinner_Menu_to_the_point_where_it_gets_a_void_pearl_plate!","-10%_lower_cost_&to_upgrade_meals_&at_the_Dinner_Table","0",],["Space_Party!!!","1","Dance_with_at_least_5_other_people_while_you're_all_in_World_4_town!","*{2%_Arcade_balls/hr","0",],["Zero_G_Scorin'","1","Get_a_Score_of_10,000,000_or_more_in_the_Astro_Colosseum","{5%_Cash_from_&Monsters","0",],["Hibernating_Gamer","1","Claim_111,000_hours_of_AFK_time._Jeez,_thats_like_an_entire_year_of_all_characters_idling_to_the_max.","*STEAM_EXCLUSIVE_&*100_gems_&*1_'72hr_time_candy'","0",],["Mutant_Massacrer","1","Defeat_both_Mutant_Minibosses,_the_W3_Slush_and_W4_Mush._You_must_defeat_Slush_before_Mush,_in_that_order.","*STEAM_EXCLUSIVE_&*RNG_item_unlock_&*Some_Gems_and_Candy","0",],["Soda_Poisoning","1","Beat_wave_50_of_Clash_of_Cans_with_3_Poisonic_Elders_at_Lv_5_or_higher._Also,_you_can't_sell_towers.","*Starfield_Belt_BG_&for_Title_Screen","0",],["The_True_King","1000000","Reach_a_total_of_1_million_Orb_Kills.","{10_Tab_4_Talent_Pts","0",],["The_True_Pirate","1000000","Reach_a_total_of_1_million_Plunderous_Kills._This_one_is_the_true_challenge_of_the_three.","{15_Tab_4_Talent_Pts_&{1%_Total_Dmg","0",],["The_True_Emperor","1000000","Reach_a_total_of_1_million_Wormhole_Kills.","{12_Tab_4_Talent_Pts","0",],["Veritable_Master","1","SECRET_ACHIEVEMENT_------------------------_Destruction_comes_to_all_who_cross_your_path,_no_matter_how_many_times_you_cross_paths.","{1_Void_Talent_Pt","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["Maple_Logger","1","Have_a_stack_of_exactly_200,000_Maple_Logs_in_your_Storage_Chest.","{1%_Damage_for_all_&characters","0",],["Vitamin_D-licious","1","Have_a_stack_of_exactly_5,000,000_Orange_Slices_in_your_Storage_Chest.","{50%_Forge_Ore_&Capacity","0",],["Wurm_Wumbo","1","Have_a_stack_of_exactly_100,000,000_Mongo_Worm_Slices_in_your_Storage_Chest.","*Wurm_Catacombs_BG","0",],["Supernatural_Gamer","1","Reach_level_300_on_any_character!_My_oh_my!_This_would_have_been_inconceivable_just_a_few_years_ago!","{10%_All_Skill_EXP","0",],["Smokin'_Stars","1","Complete_all_constellations_in_the_Smolderin'_Plateau._You_can_check_your_progress_within_the_Telescope.","{20%_All_Skill_EXP","0",],["The_Plateauourist","1","Reach_World_5,_a_personal_favorite_world_of_mine!_Look,_I_like_lava_what_can_I_say.","{4_Daily_Crystal_Mob_&Spawn_Guarantee","0",],["No_Krakens?_):","1","Reach_Wave_50_of_Citric_Conflict_tower_defence_without_placing_a_single_Kraken_Towers._Not_even_one.","{25%_Class_EXP","0",],["Artifact_Finder","1","Collect_15_Artifacts_from_Sailing","*1_Extra_Chest_Slot_in_&Sailing_Loot_Pile","0",],["Artifact_Enjoyer","1","Collect_all_30_Artifacts_from_Sailing","*Magma_Rivertown_BG","0",],["Artifact_Jones","1","Collect_all_30_ANCIENT_Artifacts_from_Sailing._All_that_glitters_is_not_gold,_but_it_sure_is_shiny!","{20_Star_Talent_Pts","0",],["Gilded_Vessel","1","Upgrade_a_boat_to_Lv_100_in_Sailing._It'll_turn_gold_to_reflect_its_power!","*1_Extra_Chest_Slot_in_&Sailing_Loot_Pile","0",],["Maroon_Warship","1","Upgrade_a_boat_to_Lv_300_in_Sailing._This_is_the_pinnacle_of_naval_prowess,_it_doesn't_get_fancier_than_this!","{1_Lv_to_all_Talents_&for_all_characters","0",],["Glory_To_Nobisect","1","Unlock_the_3rd_Divinity_God.","{10_'Tab_4'_Talent_Pts","0",],["All_Hail_Purrmep","1","Unlock_the_7th_Divinity_God.","{10_Alternate_Particle_&Alchemy_Upgrades_Per_&Day","0",],["Long_Live_Bagur","1","Unlock_the_10th_and_final_Divinity_God.","{10%_All_Skill_EXP","0",],["POiNG_Champion","1","Get_a_POiNG_score_of_25,000_or_more!_My_personal_highscore_is_38,323_at_the_time_of_coding_this!","{10_'Tab_4'_Talent_Pts","0",],["Lucky_Harvest","1","Harvest_a_plant_with_a_Bit_worth_who's_first_3_digits_are_777._For_example,_77.7K_Bits_would_count,_or_777M_Bits_too!","*1.05x_Bit_Gain_in_&Gaming","0",],["Chemical_Collector","1000","Harvest_a_total_of_1000_Chemical-type_Plants_in_Gaming.","{3%_Damage_for_all_&characters","0",],["Voraci_Vantasia","500","Harvest_a_total_of_500_Voraci-type_Plants_in_Gaming.","{10%_Divinity_Points_&Gained","0",],["Bonsai_Bonanza","100","Harvest_a_total_of_100_Bonsai-type_Plants_in_Gaming.","*W5_Shop_EZ-Access","0",],["Perfect_Trade_Deal","1","Make_a_trade_with_Blobby_G_worth_a_gold_bar_amount_that_starts_with_777,_like_777K_or_7.77M_for_example._PS;_776_and_778_work_too_lol","{1_additional_Treasure_&Per_Chest_for_Sailing","0",],["True_Naval_Captain","1","Buy_all_20_Boats_in_Sailing._Uh,_yea,_there_is_a_scroll_bar_below_the_boats,_you_can_buy_more_than_5_boats_#","{20%_Captain_EXP_&for_sailing","0",],["Legendary_Orb","1","On_your_Divine_Knight,_get_an_Orb_Score_of_400_or_more_on_OJ_Bay._This_is_the_number_above_your_Orb!","*Smoggy_Basin_BG","0",],["Legendary_Flag","1","On_your_Siege_Breaker,_get_a_Flag_Score_of_150_or_more_on_Erruption_River._This_is_the_number_above_your_Flag!","{2%_Damage_for_all_&characters","0",],["Legendary_Wormhole","1","On_your_Elemental_Sorcerer,_get_a_Wormhole_Score_of_83_or_more_on_Niagrilled_Falls._This_is_the_number_above_your_Wormhole!","{10%_Divinity_Points_&Gained","0",],["Utter_DISRESPECT","1","SECRET_ACHIEVEMENT_------------------------_Why_did_you_even_hire_the_poor_fella_in_the_first_place???","{20_Star_Talent_Pts","0",],["Sneaky_Stealing","1","SECRET_ACHIEVEMENT_------------------------_Walk_to_a_uh..._weird_location?_Well_it's_not_that_weird,_but_it's_just_like,_what_ya_doin'_back_there?","{25%_Shop_Capacity_&for_all_Town_Shops","0",],["Broken_Controller","1","SECRET_ACHIEVEMENT_------------------------_You_got..._zero?_Literally_zero??_Jeez,_Im_sorry_but_I_think_you_need_to_uninstall_^","*1.05x_Bit_Gain_in_&Gaming","0",],["Lavathian_Skulls","1","Get_a_Lava_Skull_or_higher_on_every_Smolderin'_Plateau_monster_in_the_Deathnote._Yea,_the_100M_Kill_Skull._This_is_gonna_take_a_while.","{2%_Faster_Monster_&Respawn_Time_for_&All_World_5_mobs","0",],["Seaworthy_Captain","1","Level_up_a_Sailing_Captain_to_Lv_15._Few_captains_in_the_universe_can_rival_their_ability_to_plunder!","{1%_ALL_STAT_for_&all_characters","0",],["Grand_Captain","1","Level_up_a_Sailing_Captain_to_Lv_10._They_shall_sail_the_seas_with_confidence!","{20%_Captain_EXP_&for_sailing","0",],["Hug_from_Timmy","1","SECRET_ACHIEVEMENT_------------------------_The_lil'_fella_REALLY_likes_icecream!","{10%_Monument_AFK","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["Valley_Visitor","1","Reach_World_6,_the_Spirited_Valley!_You'll_love_it_here,_all_the_spirits_are_very_friendly!","{10%_Money_for_all_&characters","0",],["Scorin'_the_Ladies","1","Have_a_stack_of_exactly_250,000_Ladybugs_in_your_Storage_Chest.","{10%_Catching_&Efficiency","0",],["Effervess_Enthusiess","1","Have_a_stack_of_exactly_5,000,000_Effervescent_Logs_in_your_Storage_Chest.","{10%_Choppin_Efficiency","0",],["That's_MY_Crown","1","Have_a_stack_of_exactly_100,000,000_Royal_Headpiece_in_your_Storage_Chest.","*Dharma_Mesa_BG","0",],["Leet_Lanterns","1","SECRET_ACHIEVEMENT_------------------------_Oh_yea,_that's_a_good_number._Sure,_it's_no_69420,_but_it's_vintage!","{4%_Damage_for_all_&characters","0",],["Lil'_Overgrowth","1","Get_an_overgrowth_of_32x_on_a_single_crop.","*1.05x_Crop_Evo_&chance","0",],["Major_Overgrowth","1","Get_an_overgrowth_of_1,024x_on_a_single_crop.","{15%_Farming_EXP","0",],["Unreal_Overgrowth","1","Get_an_overgrowth_of_8,192x_on_a_single_crop.","{20%_Class_EXP","0",],["Doctor_Repellant","1","Have_10,000_or_more_Apple_crops_in_your_Depot_at_once._You_can_lock_the_first_crop_before_it_grows_to_guarantee_an_apple!","*W6_Shop_EZ_Access","0",],["Cob_Enjoyer","1","Have_1,000,000_or_more_Corn_crops_in_your_Depot_at_once._Mmmm,_Corn!","{15%_All_Skill_EXP","0",],["Science_Undergrad","1","Find_30_unique_crops,_as_shown_by_the_Crop_Scientist!","{10%_Farm_EXP","0",],["Science_Graduate","1","Find_70_unique_crops,_as_shown_by_the_Crop_Scientist!","*Spirit_Fields_BG","0",],["Science_Post_Doc","1","Find_110_unique_crops,_as_shown_by_the_Crop_Scientist!","{1%_All_Stat_&for_all_characters","0",],["Crop_Flooding","1","SECRET_ACHIEVEMENT_------------------------_That's..._That's_enough..._THAT'S_ENOUGH_WATER!_THAT'S_ENOUGH!","{5%_Magic_Beans_&from_Legumulyte","0",],["Legumulucky","1","Make_a_crop_trade_with_the_Legumulyte_worth_exactly_777_magic_beans.","{2%_Damage_for_all_&characters","0",],["Big_Time_Land_Owner","1","Get_27_plots_of_land_in_your_farm.","*1.15x_Crop_OG_Chance","0",],["Ceramic_Sneaking","1","Reach_the_Sneaking_Floor_with_the_Petrified_Ceramist_guest.","*1.03x_Jade_Gain","0",],["Top_Floor_Sneaking","1","Reach_what_seems_like_the_top_Floor_of_Sneaking_with_the_Eldar_Kingulyte_guest.","*1.07x_Jade_Gain","0",],["Untying_Extraordinaire","1","Untie_6_other_Ninja_Twins.","*1.05x_Stealth_for_&all_Ninja_Twins","0",],["Lucky_Stealy","1","Successfully_find_6_items_in_a_row,_in_a_single_AFK_claim_within_Sneaking.","*1.05x_Jade_Gain","0",],["Yellow_Belt","1","Find_a_论50_Yellow_Belt_Sneaking_Charm._Yes,_exactly_论50.","{10%_Sneaking_EXP_gain","0",],["Straw_Hat_Stacking","1","SECRET_ACHIEVEMENT_------------------------_It's_a_shame_you_can't_wear_them_all_at_once...","*1.01x_DMG_Multiplier_&for_all_characters","0",],["Best_Bloomie","1","Get_a_Bloomy_Summoning_Familiar.","*1.05x_All_Essence_&Gain","0",],["Regalis_My_Beloved","1","Get_a_Regalis_Summoning_Familiar.","*1.01x_larger_Winners_&Bonuses_from_Summoning","0",],["This,_is,_Summoning!","1","Survive_for_5_minutes_in_The_King's_Gambit._Find_this_feature_in_Cavern_14_of_the_Hole_in_world_5.","*1.05x_All_Essence_&Gain","0",],["Summoning_CM","1","Get_10_Career_Wins_within_Summoning","{3%_Damage_for_all_&characters","0",],["Summoning_IM","1","Get_25_Career_Wins_within_Summoning","{20%_Money_for_all_&characters","0",],["Summoning_GM","1","Get_58_Career_Wins_within_Summoning","{6%_Drop_Rate_&for_all_characters","0",],["Penta_Defence","1","Reach_Wave_50_in_Breezy_Battle_without_placing_more_than_5_Towers_in_total.","*Lullaby_Airways_BG","0",],["Spectre_Stars","1","Complete_all_constellations_in_the_Spirited_Valley._You_can_check_your_progress_within_the_Telescope.","*1.01x_larger_Winners_&Bonuses_from_Summoning","0",],["Beanstacker_Trainee","1","Add_5_different_golden_foods_to_The_Beanstalk.","{2%_All_Golden_Food_&Bonuses","0",],["Big_Big_Hampter","1","SECRET_ACHIEVEMENT_------------------------_Hampter_is_worth_it!","{4%_Drop_Rate_&for_all_characters","0",],["Ghost_Buster","1","SECRET_ACHIEVEMENT_------------------------_You_took_out_the_baddest_spirit_of_them_all!","*Bamboo_Forest_BG","0",],["Beanstacker_Prodigy","1","Add_14_different_golden_foods_to_The_Beanstalk.","{3%_All_Golden_Food_&Bonuses","0",],["W6_is_Donezo","1","Get_a_Lava_Skull_or_higher_on_every_Spirited_Valley_monster_in_the_Deathnote.","*1.01x_DMG_Multiplier_&for_all_characters","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],["FILLERZZZ_ACH","20","-","*FILLERZ_&*FILLERZ_&*FILLERZ","0",],]
allMeritsDict = {
    0: {
        0: {"Name": "Shared Inventory Bags", "MaxLevel": 5},
        1: {"Name": "W1 Respawn", "MaxLevel": 10},
        2: {"Name": "Lowest Character EXP", "MaxLevel": 12},
        3: {"Name": "Hemoglobin max level", "MaxLevel": 10},
        4: {"Name": "Boss Keys dropped", "MaxLevel": 10},
        5: {"Name": "Amarok Recipes", "MaxLevel": 5},
        6: {"Name": "W1 Star Talents", "MaxLevel": 6},
        7: {"Name": "Not Implemented", "MaxLevel": 0},
    },  #World1
    1: {
        0: {"Name": "Obol Drop Rate", "MaxLevel": 7},
        1: {"Name": "W2 Respawn", "MaxLevel": 10},
        2: {"Name": "AFK Gains", "MaxLevel": 10},
        3: {"Name": "Convert Better max level", "MaxLevel": 10},
        4: {"Name": "Boss Gems dropped", "MaxLevel": 8},
        5: {"Name": "Efaunt Recipes", "MaxLevel": 5},
        6: {"Name": "W2 Star Talents", "MaxLevel": 8},
        7: {"Name": "Arcade Ball rate", "MaxLevel": 5},
    },  #World2
    2: {
        0: {"Name": "Build and Food slots", "MaxLevel": 4},
        1: {"Name": "W3 Respawn", "MaxLevel": 10},
        2: {"Name": "Max Book levels", "MaxLevel": 5},
        3: {"Name": "Telekinetic Storage max level", "MaxLevel": 10},
        4: {"Name": "Printer Sample Size", "MaxLevel": 10},
        5: {"Name": "Chizoar Recipes", "MaxLevel": 5},
        6: {"Name": "Refinery Salt Consumption", "MaxLevel": 5},
        7: {"Name": "Not Implemented", "MaxLevel": 0},
    },  #World3
    3: {
        0: {"Name": "Daily Crystals", "MaxLevel": 3},
        1: {"Name": "W4 Respawn", "MaxLevel": 10},
        2: {"Name": "Breeding Egg Capacity", "MaxLevel": 2},
        3: {"Name": "Spice Spillage max level", "MaxLevel": 5},
        4: {"Name": "Lab Connection Range", "MaxLevel": 8},
        5: {"Name": "Troll Recipes", "MaxLevel": 4},
        6: {"Name": "Additional NBLB bubbles", "MaxLevel": 3},
        7: {"Name": "Not Implemented", "MaxLevel": 0},
    },  #World4
    4: {
        0: {"Name": "Tab 4 Talent Points", "MaxLevel": 20},
        1: {"Name": "W5 Respawn", "MaxLevel": 10},
        2: {"Name": "Sailing Loot Pile Capacity", "MaxLevel": 7},
        3: {"Name": "Stat Overload max level", "MaxLevel": 10},
        4: {"Name": "W5 Skill EXP", "MaxLevel": 5},
        5: {"Name": "Kattlekruk Recipes", "MaxLevel": 9},
        6: {"Name": "Atom Upgrade cost reduction", "MaxLevel": 4},
        7: {"Name": "Not Implemented", "MaxLevel": 0},},  #World5
    5: {
        0: {"Name": "Tab 5 Talent Points", "MaxLevel": 20},
        1: {"Name": "W6 Respawn", "MaxLevel": 10},
        2: {"Name": "Farming Plots, OG, and EXP", "MaxLevel": 15},
        3: {"Name": "Jade Gain", "MaxLevel": 20},
        4: {"Name": "Summoning Winner bonuses", "MaxLevel": 10},
        5: {"Name": "Emperor Recipes", "MaxLevel": 9},
        6: {"Name": "Not Implemented", "MaxLevel": 0},
        7: {"Name": "Not Implemented", "MaxLevel": 0},
    },  #World6
    6: {
        0: {"Name": "Not Implemented", "MaxLevel": 0},
        1: {"Name": "Not Implemented", "MaxLevel": 0},
        2: {"Name": "Not Implemented", "MaxLevel": 0},
        3: {"Name": "Not Implemented", "MaxLevel": 0},
        4: {"Name": "Not Implemented", "MaxLevel": 0},
        5: {"Name": "Not Implemented", "MaxLevel": 0},
        6: {"Name": "Not Implemented", "MaxLevel": 0},
        7: {"Name": "Not Implemented", "MaxLevel": 0},
    },  #World7
    7: {
        0: {"Name": "Not Implemented", "MaxLevel": 0},
        1: {"Name": "Not Implemented", "MaxLevel": 0},
        2: {"Name": "Not Implemented", "MaxLevel": 0},
        3: {"Name": "Not Implemented", "MaxLevel": 0},
        4: {"Name": "Not Implemented", "MaxLevel": 0},
        5: {"Name": "Not Implemented", "MaxLevel": 0},
        6: {"Name": "Not Implemented", "MaxLevel": 0},
        7: {"Name": "Not Implemented", "MaxLevel": 0},
    },  #World8
}

# Each `Type` within a Stat should be sorted from best to worst (best first)
equipment_by_bonus_dict = {
    'DropRate': {
        ## Weapons
        # Fisticuffs
        'Mittens of the Gods': {'Type': 'Fisticuffs', 'Limited': False, 'Misc1': {'Bonus': 'Damage', 'Value': 120}, 'Misc2': {'Bonus': 'DropRate', 'Value': 40}, 'Image': 'mittens-of-the-gods'},
        # Spears
        'Massive Godbreaker': {'Type': 'Spear', 'Limited': False, 'Misc1': {'Bonus': 'Damage', 'Value': 60}, 'Misc2': {'Bonus': 'DropRate', 'Value': 20}, 'Image': 'massive-godbreaker'},
        # Bows
        'Doublestring Godshooter': {'Type': 'Bow', 'Limited': False, 'Misc1': {'Bonus': 'Damage', 'Value': 60}, 'Misc2': {'Bonus': 'DropRate', 'Value': 20}, 'Image': 'doublestring-godshooter'},
        # Wands
        'Magnifique Godcaster': {'Type': 'Wand', 'Limited': False, 'Misc1': {'Bonus': 'Damage', 'Value': 60}, 'Misc2': {'Bonus': 'DropRate', 'Value': 20}, 'Image': 'magnifique-godcaster'},

        ## Tools
        # Pickaxes
        'Destroyer of the Mollo Gomme': {'Type': 'Pickaxe', 'Limited': False, 'Misc1': {'Bonus': 'MiningEff', 'Value': 35}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'destroyer-of-the-mollo-gomme'},
        # Hatchets
        'Annihilator of the Yggdrasil': {'Type': 'Hatchet', 'Limited': False, 'Misc1': {'Bonus': 'ChoppingEff', 'Value': 12}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'annihilator-of-the-yggdrasil'},
        # Rods
        'Angler of the Iliunne': {'Type': 'Rod', 'Limited': False, 'Misc1': {'Bonus': 'FishingEff', 'Value': 12}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'angler-of-the-iliunne'},
        # Nets
        'Wrangler of the Qoxzul': {'Type': 'Net', 'Limited': False, 'Misc1': {'Bonus': 'CatchingEff', 'Value': 12}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'wrangler-of-the-qoxzul'},
        # Traps
        'Containment of the Zrgyios': {'Type': 'Trap', 'Limited': False, 'Misc1': {'Bonus': 'AfkGain', 'Value': 4}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'containment-of-the-zrgyios'},
        # Skulls
        'Crystal Skull of Esquire Vnoze': {'Type': 'Skull', 'Limited': False, 'Misc1': {'Bonus': 'AfkGain', 'Value': 4}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'crystal-skull-of-esquire-vnoze'},

        ## Equipment
        # Helmets
        'Emperor Kabuto': {'Type': 'Helmet', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 25}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 30}, 'Image': 'emperor-kabuto'},
        'Crown of the Gods': {'Type': 'Helmet', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 15}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 22}, 'Image': 'crown-of-the-gods'},
        'Skulled Helmet of the Divine': {'Type': 'Helmet', 'Limited': False, 'Misc1': {'Bonus': 'Damage', 'Value': 30}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'skulled-helmet-of-the-divine'},
        'Efaunt Helmet': {'Type': 'Helmet', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 5}, 'Image': 'efaunt-helmet'},
        '3rd Anniversary Ice Cream Topper': {'Type': 'Helmet', 'Limited': True, 'Misc1': {'Bonus': 'MonsterXp', 'Value': 4}, 'Misc2': {'Bonus': 'DropRate', 'Value': 3}, 'Image': 'x3rd-anniversary-ice-cream-topper'},
        # Pendants
        'Chaotic Amarok Pendant': {'Type': 'Pendant', 'Limited': False, 'Misc1': {'Bonus': 'Damage', 'Value': 20}, 'Misc2': {'Bonus': 'DropRate', 'Value': 5}, 'Image': 'chaotic-amarok-pendant'},
        'Strung Steamy': {'Type': 'Pendant', 'Limited': True, 'Misc1': {'Bonus': 'DropRate', 'Value': 3}, 'Image': 'strung-steamy'},
        # Chests
        'Emperor Sokutai Ho': {'Type': 'Chest', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 40}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 25}, 'Image': 'emperor-sokutai-ho'},
        'Robe of the Gods': {'Type': 'Chest', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 30}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 16}, 'Image': 'robe-of-the-gods'},
        # Legs
        'Emperor Zubon': {'Type': 'Legs', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 35}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 20}, 'Image': 'emperor-zubon'},
        'Tatters of the Gods': {'Type': 'Legs', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 25}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 14}, 'Image': 'tatters-of-the-gods'},
        # Feet
        'Emperor Geta': {'Type': 'Feet', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 40}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 20}, 'Image': 'emperor-geta'},
        'Drip of the Gods': {'Type': 'Feet', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 30}, 'Misc2': {'Bonus': 'MultikillPerTier', 'Value': 12}, 'Image': 'drip-of-the-gods'},
        'Devious Slippers of the Divine': {'Type': 'Feet', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 15}, 'Misc2': {'Bonus': 'Damage', 'Value': 8}, 'Image': 'devious-slippers-of-the-divine'},
        # Premium Hats
        'Siege Captain Cap': {'Type': 'Premium Hat', 'Limited': True, 'Misc1': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'siege-captain-cap'},
        'Goldberry': {'Type': 'Premium Hat', 'Limited': True, 'Misc1': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'goldberry'},
        # Trophies
        'One of the Divine': {'Type': 'Trophy', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 42}, 'Misc2': {'Bonus': 'Damage', 'Value': 35}, 'Image': 'one-of-the-divine'},
        'Luckiest Lad': {'Type': 'Trophy', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 777}, 'Image': 'luckiest-lad'},
        'Luckier Lad': {'Type': 'Trophy', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 50}, 'Misc2': {'Bonus': 'PercentLuck', 'Value': 5}, 'Image': 'luckier-lad'},
        'Lucky Lad': {'Type': 'Trophy', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 7}, 'Image': 'lucky-lad'},
        'Ultra Unboxer': {'Type': 'Trophy', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 3}, 'Image': 'ultra-unboxer'},
        # Capes
        "Lovely Balloon": {
            "Type": "Cape",
            "Limited": True,
            "Misc1": {"Bonus": "DropRate", "Value": 250},
            "Image": "lovely-balloon",
        },
        'Molten Cloak': {'Type': 'Cape', 'Limited': True, 'Misc1': {'Bonus': 'DropRate', 'Value': 30}, 'Image': 'molten-cloak'},
        'Gilded Emperor Wings': {'Type': 'Cape', 'Limited': False, 'Misc1': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'gilded-emperor-wings'},
        # Nametags
        'Deadbones Nametag': {'Type': 'Nametag', 'Limited': True, 'Misc1': {'Bonus': 'DropRateMulti', 'Value': 25}, 'Misc2': {'Bonus': 'DropRate', 'Value': 35}, 'Image': 'deadbones-nametag', 'Note': 'Also has a x1.25 Drop Rate MULTI'},
        'Balling Nametag': {'Type': 'Nametag', 'Limited': True, 'Misc1': {'Bonus': 'DropRate', 'Value': 40}, 'Image': 'balling-nametag'},
        'Treasure Nametag': {'Type': 'Nametag', 'Limited': True, 'Misc1': {'Bonus': 'DropRate', 'Value': 25}, 'Misc2': {'Bonus': 'Money', 'Value': 25}, 'Image': 'treasure-nametag'},
        'Aethermoon Nametag': {'Type': 'Nametag', 'Limited': True, 'Misc1': {'Bonus': 'AfkGain', 'Value': 80}, 'Misc2': {'Bonus': 'DropRate', 'Value': 10}, 'Image': 'aethermoon-nametag'},
        '3rd Anniversary IdleOn Nametag': {'Type': 'Nametag', 'Limited': True, 'Misc1': {'Bonus': 'AfkGain', 'Value': 3}, 'Misc2': {'Bonus': 'DropRate', 'Value': 3}, 'Image': 'x3rd-anniversary-idleon-nametag'},
        # Attire
        'Evergreen Robe': {'Type': 'Attire', 'Limited': True, 'Misc1': {'Bonus': 'ClassXp', 'Value': 100}, 'Misc2': {'Bonus': 'DropRate', 'Value': 75}, 'Image': 'evergreen-robe'},
        'Cobalt Robe': {'Type': 'Attire', 'Limited': True, 'Misc1': {'Bonus': 'Damage', 'Value': 100}, 'Misc2': {'Bonus': 'DropRate', 'Value': 60}, 'Image': 'cobalt-robe'},
        # Keychains
        'Relic Chain': {'Type': 'Keychain', 'Limited': False, 'Note': 'Relic can roll up to +16% total Drop Rate (+32% if boosted)<br>All other Tier 2 keychains can only roll up to +8% Drop Rate', 'Misc1': {'Bonus': 'DropRate', 'Value': 16}, 'Image': 'relic-chain'}
    },
    'DropRateMulti': {
        # Capes
        'Chains of the Gilded Vaultguard': {'Type': 'Cape', 'Limited': True, 'Misc1': {'Bonus': 'ClassExpMulti', 'Value': 100}, 'Misc2': {'Bonus': 'DropRateMulti', 'Value': 40}, 'Image': 'chains-of-the-gilded-vaultguard'},
        # NameTags
        'Deadbones Nametag': {'Type': 'Nametag', 'Limited': True, 'Misc1': {'Bonus': 'DropRateMulti', 'Value': 25}, 'Misc2': {'Bonus': 'DropRate', 'Value': 35}, 'Image': 'deadbones-nametag', 'Note': 'Also has a flat 35% Drop Rate bonus'},
        # Trophies
        'Nine Dart Finish': {'Type': 'Trophy', 'Limited': False, 'Misc1': {'Bonus': 'DropRateMulti', 'Value': 9}, 'Misc2': {'Bonus': 'AfkGainsMulti', 'Value': 9}, 'Image': 'nine-dart-finish'},
    }
}


def get_base_class(input_class):
    match input_class:
        case 'Warrior' | 'Barbarian' | 'Blood Berserker' | 'Death Bringer' | 'Squire' | 'Divine Knight' | 'Royal Guardian':
            return 'Warrior'
        case 'Mage' | 'Shaman' | 'Bubonic Conjuror' | 'Arcane Cultist' | 'Wizard' | 'Elemental Sorcerer':
            return 'Mage'
        case 'Archer' | 'Bowman' | 'Siege Breaker' | 'Hunter' | 'Beast Master' | 'Wind Walker':
            return 'Archer'
        case 'Journeyman' | 'Maestro' | 'Voidwalker':
            return 'Journeyman'
        case 'Beginner':
            return 'Beginner'
        case _:
            logger.warning(f'No Base Class found for {input_class}')
            return f'UnknownBaseClass-{input_class}'


def get_sub_class(input_class):
    match input_class:
        case 'Barbarian' | 'Blood Berserker' | 'Death Bringer':
            return 'Barbarian'
        case 'Squire' | 'Divine Knight' | 'Royal Guardian':
            return 'Squire'
        case 'Shaman' | 'Bubonic Conjuror' | 'Arcane Cultist':
            return 'Shaman'
        case 'Wizard' | 'Elemental Sorcerer':
            return 'Wizard'
        case 'Bowman' | 'Siege Breaker':
            return 'Bowman'
        case 'Hunter' | 'Beast Master' | 'Wind Walker':
            return 'Hunter'
        case 'Maestro' | 'Voidwalker':
            return 'Maestro'
        case 'Beginner' | 'Warrior' | 'Mage' | 'Archer' | 'Journeyman':
            return 'None'
        case _:
            logger.warning(f'No Sub Class found for {input_class}')
            return f'UnknownSubclass-{input_class}'


def get_elite_class(input_class):
    match input_class:
        case 'Blood Berserker' | 'Death Bringer':
            return 'Blood Berserker'
        case 'Divine Knight' | 'Royal Guardian':
            return 'Divine Knight'
        case 'Beast Master' | 'Wind Walker':
            return 'Beast Master'
        case 'Bubonic Conjuror' | 'Arcane Cultist':
            return 'Bubonic Conjuror'
        case 'Beast Master' | 'Windwalker':
            return 'Beast Master'
        case 'Elemental Sorcerer' | 'Siege Breaker' | 'Voidwalker':
            return input_class
        case (
            'Beginner' | 'Warrior' | 'Barbarian' | 'Squire' | 'Mage' | 'Shaman' | 'Wizard' | 'Archer' | 'Bowman' | 'Hunter' | 'Journeyman' | 'Maestro'
        ):
            return 'None'
        case _:
            logger.warning(f'No Elite Class found for {input_class}')
            return f'UnknownEliteClass-{input_class}'


def get_master_class(input_class):
    match input_class:
        case 'Death Bringer' | 'Wind Walker' | 'Arcane Cultist' | 'Royal Guardian':
            return input_class
        case (
            'Blood Berserker' | 'Divine Knight' | 'Bubonic Conjuror' | 'Elemental Sorcerer' | 'Siege Breaker' | 'Beast Master' | 'Voidwalker' | 'Beginner' | 'Warrior' | 'Barbarian' | 'Squire' | 'Mage' | 'Shaman' | 'Wizard' | 'Archer' | 'Bowman' | 'Hunter' | 'Journeyman' | 'Maestro'
        ):
            return 'None'
        case _:
            logger.warning(f'No Master Class found for {input_class}')
            return f'UnknownMasterClass-{input_class}'


specialized_skills_dict = {
    #Base classes
    'Warrior': 'Mining',
    'Archer': 'Smithing',
    'Mage': 'Chopping',

    #Subclasses
    'Barbarian': 'Fishing',
    'Squire': 'Construction',
    'Bowman': 'Catching',
    'Hunter': 'Trapping',
    'Wizard': 'Worship',
    'Shaman': 'Alchemy',

    #Elite classes
    'Blood Berserker': 'Cooking',
    'Divine Knight': 'Gaming',
    'Siege Breaker': 'Sailing',
    'Beast Master': 'Breeding',
    'Elemental Sorcerer': 'Divinity',
    'Bubonic Conjuror': 'Laboratory',

    #Master classes
    'Death Bringer': 'Farming',
    'Royal Guardian': 'Spelunking',
    'Wind Walker': 'Sneaking',
    'Arcane Cultist': 'Summoning'
}
