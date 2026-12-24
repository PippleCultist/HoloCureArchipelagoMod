from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
	from .world import HoloCureWorld

from Options import OptionError
from .options import EndGoal

# Every item must have a unique integer ID associated with it.
# We will have a lookup from item name to ID here that, in world.py, we will import and bind to the world class.
# Even if an item doesn't exist on specific options, it must be present in this lookup.

ITEM_NAME_TO_ID = {
	"HoloHouse": 1,
	"HoloCoin": 2,
	"Progressive Stage": 3,
	"Progressive Stage (Hard)": 4,
	"Time Stage 1": 5,
	"Amelia Watson": 100,
	"Gawr Gura": 101,
	"Ninomae Inanis": 102,
	"Takanashi Kiara": 103,
	"Mori Calliope": 104,
	"Hakos Baelz": 105,
	"Ouro Kronii": 106,
	"Ceres Fauna": 107,
	"Nanashi Mumei": 108,
	"Tsukumo Sana": 109,
	"IRyS": 110,
	"Shirakami Fubuki": 111,
	"Ookami Mio": 112,
	"Nekomata Okayu": 113,
	"Inugami Korone": 114,
	"Tokino Sora": 115,
	"AZki": 116,
	"Roboco-san": 117,
	"Hoshimachi Suisei": 118,
	"Sakura Miko": 119,
	"Akai Haato": 120,
	"Yozora Mel": 121,
	"Natsuiro Matsuri": 122,
	"Aki Rosenthal": 123,
	"Oozora Subaru": 124,
	"Yuzuki Choco": 125,
	"Murasaki Shion": 126,
	"Nakiri Ayame": 127,
	"Minato Aqua": 128,
	"Moona Hoshinova": 129,
	"Ayunda Risu": 130,
	"Airani Iofifteen": 131,
	"Kureiji Ollie": 132,
	"Pavolia Reine": 133,
	"Anya Melfissa": 134,
	"Kobo Kanaeru": 135,
	"Kaela Kovalskia": 136,
	"Vestia Zeta": 137,
	"Usada Pekora": 138,
	"Houshou Marine": 139,
	"Shirogane Noel": 140,
	"Shiranui Flare": 141,
	"Kiryu Coco": 142,
	"Amane Kanata": 143,
	"Tokoyami Towa": 144,
	"Tsunomaki Watame": 145,
	"Himemori Luna": 146,
	"Wamy Water": 1000,
	"Psycho Axe": 1001,
	"X-Potato": 1002,
	"Bounce Ball": 1003,
	"Sausage": 1004,
	"Glowstick": 1005,
	"Spider Cooking": 1006,
	"Plug Type Asacoco": 1007,
	"BL Book": 1008,
	"Elite Lava Bucket": 1009,
	"Holo Bomb": 1010,
	"Cutting Board": 1011,
	"Fan Beam": 1012,
	"Idol Song": 1013,
	"CEO's Tears": 1014,
	"EN's Curse": 1015,
	"Owl Dagger": 1016,
	"Progressive Wamy Water": 1200,
	"Progressive Psycho Axe": 1201,
	"Progressive X-Potato": 1202,
	"Progressive Bounce Ball": 1203,
	"Progressive Sausage": 1204,
	"Progressive Glowstick": 1205,
	"Progressive Spider Cooking": 1206,
	"Progressive Plug Type Asacoco": 1207,
	"Progressive BL Book": 1208,
	"Progressive Elite Lava Bucket": 1209,
	"Progressive Holo Bomb": 1210,
	"Progressive Cutting Board": 1211,
	"Progressive Fan Beam": 1212,
	"Progressive Idol Song": 1213,
	"Progressive CEO's Tears": 1214,
	"Progressive EN's Curse": 1215,
	"Progressive Owl Dagger": 1216,
	"Energy Drink": 2000,
	"Plushie": 2001,
	"Limiter": 2002,
	"Beetle": 2003,
	"Kusogaki Shackles": 2004,
	"Ninja Headband": 2005,
	"Chicken's Feather": 2006,
	"Raven Feather": 2007,
	"Body Pillow": 2008,
	"Full Meal": 2009,
	"Piki Piki Piman": 2010,
	"Nurse's Horn": 2011,
	"Headphones": 2012,
	"Uber Sheep": 2013,
	"Knightly Milk": 2014,
	"Sake": 2015,
	"Face Mask": 2016,
	"Credit Card": 2017,
	"Gorilla's Paw": 2018,
	"Super Chatto Time!": 2019,
	"Halu": 2020,
	"Injection Type Asacoco": 2021,
	"Idol Costume": 2022,
	"GWS Pill": 2023,
	"Just Bandage": 2024,
	"Breastplate": 2025,
	"Study Glasses": 2026,
	"Blacksmith's Gear": 2027,
	"Hope Soda": 2028,
	"Stolen Piggy Bank": 2029,
	"Candy Kingdom Sweets": 2030,
	"Researcher's Coat": 2031,
	"Membership": 2032,
	"Devil Hat": 2033,
	"Focus Shades": 2034,
	"Corporation Pin": 2035,
	"Promise Tiara": 2036,
	"Progressive Energy Drink": 2200,
	"Progressive Plushie": 2201,
	"Progressive Limiter": 2202,
	"Progressive Beetle": 2203,
	"Progressive Kusogaki Shackles": 2204,
	"Progressive Ninja Headband": 2205,
	"Progressive Chicken's Feather": 2206,
	"Progressive Raven Feather": 2207,
	"Progressive Body Pillow": 2208,
	"Progressive Full Meal": 2209,
	"Progressive Piki Piki Piman": 2210,
	"Progressive Nurse's Horn": 2211,
	"Progressive Headphones": 2212,
	"Progressive Uber Sheep": 2213,
	"Progressive Knightly Milk": 2214,
	"Progressive Sake": 2215,
	"Progressive Face Mask": 2216,
	"Progressive Credit Card": 2217,
	"Progressive Gorilla's Paw": 2218,
	"Progressive Super Chatto Time!": 2219,
	"Progressive Halu": 2220,
	"Progressive Injection Type Asacoco": 2221,
	"Progressive Idol Costume": 2222,
	"Progressive GWS Pill": 2223,
	"Progressive Just Bandage": 2224,
	"Progressive Breastplate": 2225,
	"Progressive Study Glasses": 2226,
	"Progressive Blacksmith's Gear": 2227,
	"Progressive Hope Soda": 2228,
	"Progressive Stolen Piggy Bank": 2229,
	"Progressive Candy Kingdom Sweets": 2230,
	"Progressive Researcher's Coat": 2231,
	"Progressive Membership": 2232,
	"Progressive Devil Hat": 2233,
	"Progressive Focus Shades": 2234,
	"Progressive Corporation Pin": 2235,
	"Progressive Promise Tiara": 2236,
	"Special Attack Shop Upgrade": 3000,
	"Growth Progressive Shop Upgrade": 3001,
	"Reroll Progressive Shop Upgrade": 3002,
	"Eliminate Progressive Shop Upgrade": 3003,
	"Hold Progressive Shop Upgrade": 3004,
	"Customize Shop Upgrade": 3005,
	"Supports Shop Upgrade": 3006,
	"Material Find Shop Upgrade": 3007,
	"Stamps Shop Upgrade": 3008,
	"Enchantments Shop Upgrade": 3009,
	"Fandom Shop Upgrade": 3010,
	"Fan Letters Shop Upgrade": 3011,
	"Max HP Progressive Shop Upgrade": 3012,
	"ATK Progressive Shop Upgrade": 3013,
	"SPD Progressive Shop Upgrade": 3014,
	"Crit Progressive Shop Upgrade": 3015,
	"Pick Up Range Progressive Shop Upgrade": 3016,
	"Haste Up Progressive Shop Upgrade": 3017,
	"Regen Progressive Shop Upgrade": 3018,
	"Defense Progressive Shop Upgrade": 3019,
	"Special Cooldown Reduction Progressive Shop Upgrade": 3020,
	"Skill Up Progressive Shop Upgrade": 3021,
	"EXP Gain Up Progressive Shop Upgrade": 3022,
	"Food Drops Up Progressive Shop Upgrade": 3023,
	"Money Gain Up Progressive Shop Upgrade": 3024,
	"Enhancement Rate Up Progressive Shop Upgrade": 3025,
	"Marketing Up Progressive Shop Upgrade": 3026,
	"Standard Soil": 4000,
	"Expedited Soil": 4001,
	"Enhanced Soil": 4002,
	"Wheat Seed": 4003,
	"Tomato Seed": 4004,
	"Potato Seed": 4005,
	"Rice Seed": 4006,
	"Onion Seed": 4007,
	"Carrot Seed": 4008,
	"Green Bean Seed": 4009,
	"Pepper Seed": 4010,
	"Strawberry Seed": 4011,
	"Corn Seed": 4012,
	"Radish Seed": 4013,
	"Garlic Seed": 4014,
	"Progressive Rod": 4100,
	"Progressive Axe": 4101,
	"Progressive Pickaxe": 4102,
	"Progressive Prism": 4103,
}
# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
DEFAULT_ITEM_CLASSIFICATIONS = {
	"HoloHouse": ItemClassification.progression,
	"HoloCoin": ItemClassification.filler,
	"Progressive Stage": ItemClassification.progression | ItemClassification.useful,
	"Progressive Stage (Hard)": ItemClassification.progression | ItemClassification.useful,
	"Time Stage 1": ItemClassification.progression,
	"Amelia Watson": ItemClassification.progression,
	"Gawr Gura": ItemClassification.progression,
	"Ninomae Inanis": ItemClassification.progression,
	"Takanashi Kiara": ItemClassification.progression,
	"Mori Calliope": ItemClassification.progression,
	"Hakos Baelz": ItemClassification.progression,
	"Ouro Kronii": ItemClassification.progression,
	"Ceres Fauna": ItemClassification.progression,
	"Nanashi Mumei": ItemClassification.progression,
	"Tsukumo Sana": ItemClassification.progression,
	"IRyS": ItemClassification.progression,
	"Shirakami Fubuki": ItemClassification.progression,
	"Ookami Mio": ItemClassification.progression,
	"Nekomata Okayu": ItemClassification.progression,
	"Inugami Korone": ItemClassification.progression,
	"Tokino Sora": ItemClassification.progression,
	"AZki": ItemClassification.progression,
	"Roboco-san": ItemClassification.progression,
	"Hoshimachi Suisei": ItemClassification.progression,
	"Sakura Miko": ItemClassification.progression,
	"Akai Haato": ItemClassification.progression,
	"Yozora Mel": ItemClassification.progression,
	"Natsuiro Matsuri": ItemClassification.progression,
	"Aki Rosenthal": ItemClassification.progression,
	"Yuzuki Choco": ItemClassification.progression,
	"Oozora Subaru": ItemClassification.progression,
	"Murasaki Shion": ItemClassification.progression,
	"Nakiri Ayame": ItemClassification.progression,
	"Minato Aqua": ItemClassification.progression,
	"Moona Hoshinova": ItemClassification.progression,
	"Airani Iofifteen": ItemClassification.progression,
	"Ayunda Risu": ItemClassification.progression,
	"Kureiji Ollie": ItemClassification.progression,
	"Pavolia Reine": ItemClassification.progression,
	"Anya Melfissa": ItemClassification.progression,
	"Kobo Kanaeru": ItemClassification.progression,
	"Kaela Kovalskia": ItemClassification.progression,
	"Vestia Zeta": ItemClassification.progression,
	"Usada Pekora": ItemClassification.progression,
	"Shirogane Noel": ItemClassification.progression,
	"Shiranui Flare": ItemClassification.progression,
	"Houshou Marine": ItemClassification.progression,
	"Kiryu Coco": ItemClassification.progression,
	"Amane Kanata": ItemClassification.progression,
	"Tsunomaki Watame": ItemClassification.progression,
	"Tokoyami Towa": ItemClassification.progression,
	"Himemori Luna": ItemClassification.progression,
	"Wamy Water": ItemClassification.progression,
	"Psycho Axe": ItemClassification.progression,
	"X-Potato": ItemClassification.progression,
	"Bounce Ball": ItemClassification.progression,
	"Sausage": ItemClassification.progression,
	"Glowstick": ItemClassification.progression,
	"Spider Cooking": ItemClassification.progression,
	"Plug Type Asacoco": ItemClassification.progression,
	"BL Book": ItemClassification.progression,
	"Elite Lava Bucket": ItemClassification.progression,
	"Holo Bomb": ItemClassification.progression,
	"Cutting Board": ItemClassification.progression,
	"Fan Beam": ItemClassification.progression,
	"Idol Song": ItemClassification.progression,
	"CEO's Tears": ItemClassification.progression,
	"EN's Curse": ItemClassification.progression,
	"Owl Dagger": ItemClassification.progression,
	"Energy Drink": ItemClassification.progression,
	"Plushie": ItemClassification.progression,
	"Limiter": ItemClassification.progression,
	"Beetle": ItemClassification.progression,
	"Kusogaki Shackles": ItemClassification.progression,
	"Ninja Headband": ItemClassification.progression,
	"Chicken's Feather": ItemClassification.progression,
	"Raven Feather": ItemClassification.progression,
	"Body Pillow": ItemClassification.progression,
	"Full Meal": ItemClassification.progression,
	"Piki Piki Piman": ItemClassification.progression,
	"Nurse's Horn": ItemClassification.progression,
	"Headphones": ItemClassification.progression,
	"Uber Sheep": ItemClassification.progression,
	"Knightly Milk": ItemClassification.progression,
	"Sake": ItemClassification.progression,
	"Face Mask": ItemClassification.progression,
	"Credit Card": ItemClassification.progression,
	"Gorilla's Paw": ItemClassification.progression,
	"Super Chatto Time!": ItemClassification.progression,
	"Halu": ItemClassification.progression,
	"Injection Type Asacoco": ItemClassification.progression,
	"Idol Costume": ItemClassification.progression,
	"GWS Pill": ItemClassification.progression,
	"Just Bandage": ItemClassification.progression,
	"Breastplate": ItemClassification.progression,
	"Study Glasses": ItemClassification.progression,
	"Blacksmith's Gear": ItemClassification.progression,
	"Hope Soda": ItemClassification.progression,
	"Stolen Piggy Bank": ItemClassification.progression,
	"Candy Kingdom Sweets": ItemClassification.progression,
	"Researcher's Coat": ItemClassification.progression,
	"Membership": ItemClassification.progression,
	"Devil Hat": ItemClassification.progression,
	"Focus Shades": ItemClassification.progression,
	"Corporation Pin": ItemClassification.progression,
	"Promise Tiara": ItemClassification.progression,
	"Progressive Wamy Water": ItemClassification.progression,
	"Progressive Psycho Axe": ItemClassification.progression,
	"Progressive X-Potato": ItemClassification.progression,
	"Progressive Bounce Ball": ItemClassification.progression,
	"Progressive Sausage": ItemClassification.progression,
	"Progressive Glowstick": ItemClassification.progression,
	"Progressive Spider Cooking": ItemClassification.progression,
	"Progressive Plug Type Asacoco": ItemClassification.progression,
	"Progressive BL Book": ItemClassification.progression,
	"Progressive Elite Lava Bucket": ItemClassification.progression,
	"Progressive Holo Bomb": ItemClassification.progression,
	"Progressive Cutting Board": ItemClassification.progression,
	"Progressive Fan Beam": ItemClassification.progression,
	"Progressive Idol Song": ItemClassification.progression,
	"Progressive CEO's Tears": ItemClassification.progression,
	"Progressive EN's Curse": ItemClassification.progression,
	"Progressive Owl Dagger": ItemClassification.progression,
	"Progressive Energy Drink": ItemClassification.progression,
	"Progressive Plushie": ItemClassification.progression,
	"Progressive Limiter": ItemClassification.progression,
	"Progressive Beetle": ItemClassification.progression,
	"Progressive Kusogaki Shackles": ItemClassification.progression,
	"Progressive Ninja Headband": ItemClassification.progression,
	"Progressive Chicken's Feather": ItemClassification.progression,
	"Progressive Raven Feather": ItemClassification.progression,
	"Progressive Body Pillow": ItemClassification.progression,
	"Progressive Full Meal": ItemClassification.progression,
	"Progressive Piki Piki Piman": ItemClassification.progression,
	"Progressive Nurse's Horn": ItemClassification.progression,
	"Progressive Headphones": ItemClassification.progression,
	"Progressive Uber Sheep": ItemClassification.progression,
	"Progressive Knightly Milk": ItemClassification.progression,
	"Progressive Sake": ItemClassification.progression,
	"Progressive Face Mask": ItemClassification.progression,
	"Progressive Credit Card": ItemClassification.progression,
	"Progressive Gorilla's Paw": ItemClassification.progression,
	"Progressive Super Chatto Time!": ItemClassification.progression,
	"Progressive Halu": ItemClassification.progression,
	"Progressive Injection Type Asacoco": ItemClassification.progression,
	"Progressive Idol Costume": ItemClassification.progression,
	"Progressive GWS Pill": ItemClassification.progression,
	"Progressive Just Bandage": ItemClassification.progression,
	"Progressive Breastplate": ItemClassification.progression,
	"Progressive Study Glasses": ItemClassification.progression,
	"Progressive Blacksmith's Gear": ItemClassification.progression,
	"Progressive Hope Soda": ItemClassification.progression,
	"Progressive Stolen Piggy Bank": ItemClassification.progression,
	"Progressive Candy Kingdom Sweets": ItemClassification.progression,
	"Progressive Researcher's Coat": ItemClassification.progression,
	"Progressive Membership": ItemClassification.progression,
	"Progressive Devil Hat": ItemClassification.progression,
	"Progressive Focus Shades": ItemClassification.progression,
	"Progressive Corporation Pin": ItemClassification.progression,
	"Progressive Promise Tiara": ItemClassification.progression,
	"Special Attack Shop Upgrade": ItemClassification.progression,
	"Growth Progressive Shop Upgrade": ItemClassification.useful,
	"Reroll Progressive Shop Upgrade": ItemClassification.useful,
	"Eliminate Progressive Shop Upgrade": ItemClassification.useful,
	"Hold Progressive Shop Upgrade": ItemClassification.useful,
	"Customize Shop Upgrade": ItemClassification.useful,
	"Supports Shop Upgrade": ItemClassification.useful,
	"Material Find Shop Upgrade": ItemClassification.useful,
	"Stamps Shop Upgrade": ItemClassification.progression,
	"Enchantments Shop Upgrade": ItemClassification.useful,
	"Fandom Shop Upgrade": ItemClassification.progression,
	"Fan Letters Shop Upgrade": ItemClassification.progression,
	"Max HP Progressive Shop Upgrade": ItemClassification.progression,
	"ATK Progressive Shop Upgrade": ItemClassification.progression,
	"SPD Progressive Shop Upgrade": ItemClassification.progression,
	"Crit Progressive Shop Upgrade": ItemClassification.progression,
	"Pick Up Range Progressive Shop Upgrade": ItemClassification.progression,
	"Haste Up Progressive Shop Upgrade": ItemClassification.progression,
	"Regen Progressive Shop Upgrade": ItemClassification.useful,
	"Defense Progressive Shop Upgrade": ItemClassification.useful,
	"Special Cooldown Reduction Progressive Shop Upgrade": ItemClassification.useful,
	"Skill Up Progressive Shop Upgrade": ItemClassification.useful,
	"EXP Gain Up Progressive Shop Upgrade": ItemClassification.progression,
	"Food Drops Up Progressive Shop Upgrade": ItemClassification.useful,
	"Money Gain Up Progressive Shop Upgrade": ItemClassification.progression,
	"Enhancement Rate Up Progressive Shop Upgrade": ItemClassification.progression,
	"Marketing Up Progressive Shop Upgrade": ItemClassification.progression,
	"Standard Soil": ItemClassification.progression,
	"Expedited Soil": ItemClassification.progression,
	"Enhanced Soil": ItemClassification.progression,
	"Wheat Seed": ItemClassification.progression,
	"Tomato Seed": ItemClassification.progression,
	"Potato Seed": ItemClassification.progression,
	"Rice Seed": ItemClassification.progression,
	"Onion Seed": ItemClassification.progression,
	"Carrot Seed": ItemClassification.progression,
	"Green Bean Seed": ItemClassification.progression,
	"Pepper Seed": ItemClassification.progression,
	"Strawberry Seed": ItemClassification.progression,
	"Corn Seed": ItemClassification.progression,
	"Radish Seed": ItemClassification.progression,
	"Garlic Seed": ItemClassification.progression,
	"Progressive Rod": ItemClassification.progression,
	"Progressive Axe": ItemClassification.progression,
	"Progressive Pickaxe": ItemClassification.progression,
	"Progressive Prism": ItemClassification.useful,
}


# Each Item instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Item class and override the "game" field.
class HoloCureItem(Item):
	game = "HoloCure"


# Ontop of our regular itempool, our world must be able to create arbitrary amounts of filler as requested by core.
# To do this, it must define a function called world.get_filler_item_name(), which we will define in world.py later.
# For now, let's make a function that returns the name of a random filler item here in items.py.
def get_random_filler_item_name(world: HoloCureWorld) -> str:
	# APQuest has an option called "trap_chance".
	# This is the percentage chance that each filler item is a Math Trap instead of a Confetti Cannon.
	# For this purpose, we need to use a random generator.

	# IMPORTANT: Whenever you need to use a random generator, you must use world.random.
	# This ensures that generating with the same generator seed twice yields the same output.
	# DO NOT use a bare random object from Python's built-in random module.
#    if world.random.randint(0, 99) < world.options.trap_chance:
#        return "Math Trap"
	return "HoloCoin"


def create_item_with_correct_classification(world: HoloCureWorld, name: str) -> HoloCureItem:
	# Our world class must have a create_item() function that can create any of our items by name at any time.
	# So, we make this helper function that creates the item by name with the correct classification.
	# Note: This function's content could just be the contents of world.create_item in world.py directly,
	# but it seemed nicer to have it in its own function over here in items.py.
	classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

	# It is perfectly normal and valid for an item's classification to differ based on the player's options.
	# In our case, Health Upgrades are only relevant to logic (and thus labeled as "progression") in hard mode.
#    if name == "Health Upgrade" and world.options.hard_mode:
#        classification = ItemClassification.progression

	return HoloCureItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


# With those two helper functions defined, let's now get to actually creating and submitting our itempool.
def create_all_items(world: HoloCureWorld) -> None:
	from .rules import is_stage_enabled, is_holo_house_enabled
	# This is the function in which we will create all the items that this world submits to the multiworld item pool.
	# There must be exactly as many items as there are locations.
	# In our case, there are either six or seven locations.
	# We must make sure that when there are six locations, there are six items,
	# and when there are seven locations, there are seven items.

	# Creating items should generally be done via the world's create_item method.
	# First, we create a list containing all the items that always exist.

	itempool: list[Item] = []

	stages: list[Item] = [
		world.create_item("Progressive Stage"),
		world.create_item("Progressive Stage"),
		world.create_item("Progressive Stage"),
		world.create_item("Progressive Stage"),
		world.create_item("Progressive Stage"),
		world.create_item("Progressive Stage"),
		world.create_item("Time Stage 1"),
		world.create_item("Progressive Prism"),
		world.create_item("Progressive Prism"),
		world.create_item("Progressive Prism"),
		world.create_item("Progressive Prism"),
		world.create_item("Progressive Prism"),
		world.create_item("Progressive Prism"),
	]

#	if world.options.enable_hard_stages:
	for i in range(6):
		stages.append(world.create_item("Progressive Stage (Hard)"))

	character_names: list[str] = [
		"Amelia Watson",
		"Gawr Gura",
		"Ninomae Inanis",
		"Takanashi Kiara",
		"Mori Calliope",
		"Hakos Baelz",
		"Ouro Kronii",
		"Ceres Fauna",
		"Nanashi Mumei",
		"Tsukumo Sana",
		"IRyS",
		"Shirakami Fubuki",
		"Ookami Mio",
		"Nekomata Okayu",
		"Inugami Korone",
		"Tokino Sora",
		"AZki",
		"Roboco-san",
		"Hoshimachi Suisei",
		"Sakura Miko",
		"Akai Haato",
		"Yozora Mel",
		"Natsuiro Matsuri",
		"Aki Rosenthal",
		"Yuzuki Choco",
		"Oozora Subaru",
		"Murasaki Shion",
		"Nakiri Ayame",
		"Minato Aqua",
		"Moona Hoshinova",
		"Airani Iofifteen",
		"Ayunda Risu",
		"Kureiji Ollie",
		"Pavolia Reine",
		"Anya Melfissa",
		"Kobo Kanaeru",
		"Kaela Kovalskia",
		"Vestia Zeta",
		"Usada Pekora",
		"Shirogane Noel",
		"Shiranui Flare",
		"Houshou Marine",
		"Kiryu Coco",
		"Amane Kanata",
		"Tsunomaki Watame",
		"Tokoyami Towa",
		"Himemori Luna",
	]

	characters: list[Item] = [world.create_item(character_name) for character_name in character_names if len(world.options.hololive_member_include_list.value) == 0 or character_name in world.options.hololive_member_include_list.value]
	

	shop: list[Item] = [
		world.create_item("Growth Progressive Shop Upgrade"),
		world.create_item("Growth Progressive Shop Upgrade"),
		world.create_item("Growth Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Reroll Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Eliminate Progressive Shop Upgrade"),
		world.create_item("Hold Progressive Shop Upgrade"),
		world.create_item("Hold Progressive Shop Upgrade"),
		world.create_item("Hold Progressive Shop Upgrade"),
		world.create_item("Hold Progressive Shop Upgrade"),
		world.create_item("Hold Progressive Shop Upgrade"),
		world.create_item("Customize Shop Upgrade"),
		world.create_item("Supports Shop Upgrade"),
		world.create_item("Material Find Shop Upgrade"),
		world.create_item("Stamps Shop Upgrade"),
		world.create_item("Enchantments Shop Upgrade"),
		world.create_item("Fandom Shop Upgrade"),
		world.create_item("Fan Letters Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("Max HP Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("ATK Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("SPD Progressive Shop Upgrade"),
		world.create_item("Crit Progressive Shop Upgrade"),
		world.create_item("Crit Progressive Shop Upgrade"),
		world.create_item("Crit Progressive Shop Upgrade"),
		world.create_item("Crit Progressive Shop Upgrade"),
		world.create_item("Crit Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Pick Up Range Progressive Shop Upgrade"),
		world.create_item("Haste Up Progressive Shop Upgrade"),
		world.create_item("Haste Up Progressive Shop Upgrade"),
		world.create_item("Haste Up Progressive Shop Upgrade"),
		world.create_item("Haste Up Progressive Shop Upgrade"),
		world.create_item("Regen Progressive Shop Upgrade"),
		world.create_item("Regen Progressive Shop Upgrade"),
		world.create_item("Regen Progressive Shop Upgrade"),
		world.create_item("Regen Progressive Shop Upgrade"),
		world.create_item("Regen Progressive Shop Upgrade"),
		world.create_item("Defense Progressive Shop Upgrade"),
		world.create_item("Defense Progressive Shop Upgrade"),
		world.create_item("Defense Progressive Shop Upgrade"),
		world.create_item("Defense Progressive Shop Upgrade"),
		world.create_item("Defense Progressive Shop Upgrade"),
		world.create_item("Special Cooldown Reduction Progressive Shop Upgrade"),
		world.create_item("Special Cooldown Reduction Progressive Shop Upgrade"),
		world.create_item("Special Cooldown Reduction Progressive Shop Upgrade"),
		world.create_item("Special Cooldown Reduction Progressive Shop Upgrade"),
		world.create_item("Special Cooldown Reduction Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("Skill Up Progressive Shop Upgrade"),
		world.create_item("EXP Gain Up Progressive Shop Upgrade"),
		world.create_item("EXP Gain Up Progressive Shop Upgrade"),
		world.create_item("EXP Gain Up Progressive Shop Upgrade"),
		world.create_item("EXP Gain Up Progressive Shop Upgrade"),
		world.create_item("EXP Gain Up Progressive Shop Upgrade"),
		world.create_item("Food Drops Up Progressive Shop Upgrade"),
		world.create_item("Food Drops Up Progressive Shop Upgrade"),
		world.create_item("Food Drops Up Progressive Shop Upgrade"),
		world.create_item("Food Drops Up Progressive Shop Upgrade"),
		world.create_item("Food Drops Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Money Gain Up Progressive Shop Upgrade"),
		world.create_item("Enhancement Rate Up Progressive Shop Upgrade"),
		world.create_item("Enhancement Rate Up Progressive Shop Upgrade"),
		world.create_item("Enhancement Rate Up Progressive Shop Upgrade"),
		world.create_item("Enhancement Rate Up Progressive Shop Upgrade"),
		world.create_item("Enhancement Rate Up Progressive Shop Upgrade"),
		world.create_item("Marketing Up Progressive Shop Upgrade"),
		world.create_item("Marketing Up Progressive Shop Upgrade"),
		world.create_item("Marketing Up Progressive Shop Upgrade"),
		world.create_item("Marketing Up Progressive Shop Upgrade"),
		world.create_item("Marketing Up Progressive Shop Upgrade"),
	]

	if not world.options.enable_easier_start:
		shop += [
			world.create_item("ATK Progressive Shop Upgrade"),
			world.create_item("SPD Progressive Shop Upgrade"),
			world.create_item("Haste Up Progressive Shop Upgrade"),
		]
	else:
		world.push_precollected(world.create_item("ATK Progressive Shop Upgrade"))
		world.push_precollected(world.create_item("SPD Progressive Shop Upgrade"))
		world.push_precollected(world.create_item("Haste Up Progressive Shop Upgrade"))

	if world.options.enable_start_with_special:
		world.push_precollected(world.create_item("Special Attack Shop Upgrade"))
	else:
		shop.append(world.create_item("Special Attack Shop Upgrade"))

	if is_holo_house_enabled(world):
		if not is_stage_enabled(world):
			world.push_precollected(world.create_item("HoloHouse"))
		else:
			itempool += [world.create_item("HoloHouse")]
		holo_house_items: list[Item] = [
			world.create_item("Progressive Rod"),
			world.create_item("Progressive Rod"),
			world.create_item("Progressive Rod"),
			world.create_item("Progressive Rod"),
			world.create_item("Progressive Rod"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Axe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Progressive Pickaxe"),
			world.create_item("Standard Soil"),
			world.create_item("Expedited Soil"),
			world.create_item("Enhanced Soil"),
			world.create_item("Wheat Seed"),
			world.create_item("Tomato Seed"),
			world.create_item("Potato Seed"),
			world.create_item("Rice Seed"),
			world.create_item("Onion Seed"),
			world.create_item("Carrot Seed"),
			world.create_item("Green Bean Seed"),
			world.create_item("Pepper Seed"),
			world.create_item("Strawberry Seed"),
			world.create_item("Corn Seed"),
			world.create_item("Radish Seed"),
			world.create_item("Garlic Seed"),
		]
		itempool += holo_house_items

	start_char_list = world.random.sample(characters, min(world.options.starting_hololive_member_count, len(characters)))
	[world.push_precollected(curItem) for curItem in start_char_list]

	if is_stage_enabled(world):
		weapons = [
			"Wamy Water",
			"Psycho Axe",
			"X-Potato",
			"Bounce Ball",
			"Sausage",
			"Glowstick",
			"Spider Cooking",
			"Plug Type Asacoco",
			"BL Book",
			"Elite Lava Bucket",
			"Holo Bomb",
			"Cutting Board",
			"Fan Beam",
			"Idol Song",
			"CEO's Tears",
			"EN's Curse",
			"Owl Dagger",
		]

		items = [
			"Energy Drink",
			"Plushie",
			"Limiter",
			"Beetle",
			"Kusogaki Shackles",
			"Ninja Headband",
			"Chicken's Feather",
			"Raven Feather",
			"Body Pillow",
			"Full Meal",
			"Piki Piki Piman",
			"Nurse's Horn",
			"Headphones",
			"Uber Sheep",
			"Knightly Milk",
			"Sake",
			"Face Mask",
			"Credit Card",
			"Gorilla's Paw",
			"Super Chatto Time!",
			"Halu",
			"Injection Type Asacoco",
			"Idol Costume",
			"GWS Pill",
			"Just Bandage",
			"Breastplate",
			"Study Glasses",
			"Blacksmith's Gear",
			"Hope Soda",
			"Stolen Piggy Bank",
			"Candy Kingdom Sweets",
			"Researcher's Coat",
			"Membership",
			"Devil Hat",
			"Focus Shades",
			"Corporation Pin",
			"Promise Tiara",
		]
		start_weapon_list = world.random.sample(weapons, world.options.starting_weapon_count)
		start_items_list = world.random.sample(items, world.options.starting_item_count)
		world.push_precollected(world.create_item("Progressive Stage"))

		if not world.options.enable_item_level_caps:
			[world.push_precollected(world.create_item(curItem)) for curItem in start_weapon_list]
			[world.push_precollected(world.create_item(curItem)) for curItem in start_items_list]
			itempool += [world.create_item(weapon) for weapon in weapons if weapon not in start_weapon_list]
			itempool += [world.create_item(item) for item in items if item not in start_items_list]
		else:
			[world.push_precollected(world.create_item("Progressive " + curItem)) for curItem in start_weapon_list]
			[world.push_precollected(world.create_item("Progressive " + curItem)) for curItem in start_items_list]

			item_levels = {
				"Energy Drink": 3,
				"Plushie": 3,
				"Limiter": 3,
				"Beetle": 3,
				"Kusogaki Shackles": 3,
				"Ninja Headband": 3,
				"Chicken's Feather": 3,
				"Raven Feather": 1,
				"Body Pillow": 5,
				"Full Meal": 1,
				"Piki Piki Piman": 3,
				"Nurse's Horn": 3,
				"Headphones": 5,
				"Uber Sheep": 5,
				"Knightly Milk": 3,
				"Sake": 3,
				"Face Mask": 1,
				"Credit Card": 5,
				"Gorilla's Paw": 3,
				"Super Chatto Time!": 5,
				"Halu": 5,
				"Injection Type Asacoco": 3,
				"Idol Costume": 5,
				"GWS Pill": 3,
				"Just Bandage": 3,
				"Breastplate": 3,
				"Study Glasses": 5,
				"Blacksmith's Gear": 3,
				"Hope Soda": 5,
				"Stolen Piggy Bank": 3,
				"Candy Kingdom Sweets": 3,
				"Researcher's Coat": 3,
				"Membership": 3,
				"Devil Hat": 3,
				"Focus Shades": 3,
				"Corporation Pin": 3,
				"Promise Tiara": 3
			}
			# TODO: Need to fix this since it doesn't work well with duplicates
			# TODO: Maybe just have the initial list be names only and then generate the items here
			for weapon in weapons:
				num_weapons = 7 - (1 if weapon in start_weapon_list else 0)
				for i in range(num_weapons):
					itempool.append(world.create_item("Progressive " + weapon))
			for item in items:
				num_items = item_levels[item] - (1 if item in start_items_list else 0)
				for i in range(num_items):
					itempool.append(world.create_item("Progressive " + item))
		itempool += shop
		itempool += stages
	
	itempool += [char for char in characters if char not in start_char_list]

	# Archipelago requires that each world submits as many locations as it submits items.
	# This is where we can use our filler and trap items.
	# APQuest has two of these: The Confetti Cannon and the Math Trap.
	# (Unfortunately, Archipelago is a bit ambiguous about its terminology here:
	#  "filler" is an ItemClassification separate from "trap", but in a lot of its functions,
	#  Archipelago will use "filler" to just mean "an additional item created to fill out the itempool".
	#  "Filler" in this sense can technically have any ItemClassification,
	#  but most commonly ItemClassification.filler or ItemClassification.trap.
	#  Starting here, the word "filler" will be used to collectively refer to APQuest's Confetti Cannon and Math Trap,
	#  which are ItemClassification.filler and ItemClassification.trap respectively.)
	# Creating filler items works the same as any other item. But there is a question:
	# How many filler items do we actually need to create?
	# In regions.py, we created either six or seven locations depending on the "extra_starting_chest" option.
	# In this function, we have created five or six items depending on whether the "hammer" option is enabled.
	# We *could* have a really complicated if-else tree checking the options again, but there is a better way.
	# We can compare the size of our itempool so far to the number of locations in our world.

	# The length of our itempool is easy to determine, since we have it as a list.
	number_of_items = len(itempool)

	# The number of locations is also easy to determine, but we have to be careful.
	# Just calling len(world.get_locations()) would report an incorrect number, because of our *event locations*.
	# What we actually want is the number of *unfilled* locations. Luckily, there is a helper method for this:
	number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

	# TODO: See if there's a better way than this
	#if not getattr(world.multiworld, "generation_is_fake", False):
	#	if number_of_items > len(world.valid_locations):
	#		raise OptionError('More items than valid locations')

	# Now, we just subtract the number of items from the number of locations to get the number of empty item slots.
	needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

	# Finally, we create that many filler items and add them to the itempool.
	# To create our filler, we could just use world.create_item("Confetti Cannon").
	# But there is an alternative that works even better for most worlds, including APQuest.
	# As discussed above, our world must have a get_filler_item_name() function defined,
	# which must return the name of an infinitely repeatable filler item.
	# Defining this function enables the use of a helper function called world.create_filler().
	# You can just use this function directly to create as many filler items as you need to complete your itempool.
	itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

	# But... is that the right option for your game? Let's explore that.
	# For some games, the concepts of "regular itempool filler" and "additionally created filler" are different.
	# These games might want / require specific amounts of specific filler items in their regular pool.
	# To achieve this, they will have to intentionally create the correct quantities using world.create_item().
	# They may still use world.create_filler() to fill up the rest of their itempool with "repeatable filler",
	# after creating their "specific quantity" filler and still having room left over.

	# But there are many other games which *only* have infinitely repeatable filler items.
	# They don't care about specific amounts of specific filler items, instead only caring about the proportions.
	# In this case, world.create_filler() can just be used for the entire filler itempool.
	# APQuest is one of these games:
	# Regardless of whether it's filler for the regular itempool or additional filler for item links / etc.,
	# we always just want a Confetti Cannon or a Math Trap depending on the "trap_chance" option.
	# We defined this behavior in our get_random_filler_item_name() function, which in world.py,
	# we'll bind to world.get_filler_item_name(). So, we can just use world.create_filler() for all of our filler.

	# Anyway. With our world's itempool finalized, we now need to submit it to the multiworld itempool.
	# This is how the generator actually knows about the existence of our items.
	world.multiworld.itempool += itempool

	# Sometimes, you might want the player to start with certain items already in their inventory.
	# These items are called "precollected items".
	# They will be sent as soon as they connect for the first time (depending on your client's item handling flag).
	# Players can add precollected items themselves via the generic "start_inventory" option.
	# If you want to add your own precollected items, you can do so via world.push_precollected().