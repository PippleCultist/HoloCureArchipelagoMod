from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle, OptionSet

# In this file, we define the options the player can pick.
# The most common types of options are Toggle, Range and Choice.

# Options will be in the game's template yaml.
# They will be represented by checkboxes, sliders etc. on the game's options page on the website.
# (Note: Options can also be made invisible from either of these places by overriding Option.visibility.
#  APQuest doesn't have an example of this, but this can be used for secret / hidden / advanced options.)

# For further reading on options, you can also read the Options API Document:
# https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/options%20api.md


class EndGoal(Choice):
	"""The end goal required to beat the game.
	Stage: Beat all 5 normal stages

	Stage Hard: Beat all 4 hard stages

	Shop: Buy out every shop upgrade

	Stage Member: Beat stages with enough unique hololive members

	Achievement: Obtain enough achievements"""
	display_name = "End Goal"
	option_stage = 1
	option_stage_hard = 2
	option_shop = 3
	option_stage_member = 4
	option_achievement = 5
	default = 1

class HololiveMemberGoal(Range):
	"""
	The amount of unique hololive member clears needed for the goal
	"""
	display_name = "Hololive Member Goal"
	range_start = 1
	range_end = 47
	default = 15

class AchievementGoal(Range):
	"""
	The amount of unique achievements needed for the goal
	"""
	display_name = "Achievement Goal"
	range_start = 1
	range_end = 201
	default = 70

# The first type of Option we'll discuss is the Toggle.
# A toggle is an option that can either be on or off. This will be represented by a checkbox on the website.
# The default for a toggle is "off".
# If you want a toggle to be on by default, you can use the "DefaultOnToggle" class instead of the "Toggle" class.
class GrindyChecks(Toggle):
	"""
	Controls if gachikoi, get some help, and tower of suffering are considered as checks
	"""

	# The docstring of an option is used as the description on the website and in the template yaml.

	# You'll also want to set a display name, which will determine what the option is called on the website.
	display_name = "Grindy Checks"

class EnableStage(DefaultOnToggle):
	"""
	Controls if stage mode is enabled or not
	"""

	display_name = "Enable Stage"

class EnableHoloHouseRandomization(DefaultOnToggle):
	"""
	Controls if HoloHouse randomization and new HoloHouse checks is enabled or not
	"""

	display_name = "Enable HoloHouse Randomization"

class EnableUniqueEnemyChecks(DefaultOnToggle):
	"""
	Controls if enemy checks is enabled or not
	"""

	display_name = "Enable Unique Enemy Checks"

#class EnableHardStages(DefaultOnToggle):
	"""
	Controls if hard stage is enabled
	"""

#	display_name = "Enable Hard Stages"

class HololiveMemberIncludeList(OptionSet):
	"""Always include these Hololive Members
	
	Amelia Watson, Gawr Gura, Ninomae Inanis, Takanashi Kiara, Mori Calliope, Hakos Baelz, Ouro Kronii, Ceres Fauna, Nanashi Mumei
	Tsukumo Sana, IRyS, Shirakami Fubuki, Ookami Mio, Nekomata Okayu, Inugami Korone, Tokino Sora, AZki, Roboco-san, Hoshimachi Suisei
	Sakura Miko, Akai Haato, Yozora Mel, Natsuiro Matsuri, Aki Rosenthal, Yuzuki Choco, Oozora Subaru, Murasaki Shion, Nakiri Ayame
	Minato Aqua, Moona Hoshinova, Airani Iofifteen, Ayunda Risu, Kureiji Ollie, Pavolia Reine, Anya Melfissa, Kobo Kanaeru
	Kaela Kovalskia, Vestia Zeta, Usada Pekora, Shirogane Noel, Shiranui Flare, Houshou Marine, Kiryu Coco, Amane Kanata, Tsunomaki Watame
	Tokoyami Towa, Himemori Luna
	"""

	rich_text_doc = True
	display_name = "Hololive Member Include List"
	valid_keys = ["Amelia Watson", "Gawr Gura", "Ninomae Inanis", "Takanashi Kiara", "Mori Calliope", "Hakos Baelz",
	"Ouro Kronii", "Ceres Fauna", "Nanashi Mumei", "Tsukumo Sana", "IRyS", "Shirakami Fubuki", "Ookami Mio",
	"Nekomata Okayu", "Inugami Korone", "Tokino Sora", "AZki", "Roboco-san", "Hoshimachi Suisei", "Sakura Miko",
	"Akai Haato", "Yozora Mel", "Natsuiro Matsuri", "Aki Rosenthal", "Yuzuki Choco", "Oozora Subaru", "Murasaki Shion",
	"Nakiri Ayame", "Minato Aqua", "Moona Hoshinova", "Airani Iofifteen", "Ayunda Risu", "Kureiji Ollie", "Pavolia Reine",
	"Anya Melfissa", "Kobo Kanaeru", "Kaela Kovalskia", "Vestia Zeta", "Usada Pekora", "Shirogane Noel", "Shiranui Flare",
	"Houshou Marine", "Kiryu Coco", "Amane Kanata", "Tsunomaki Watame", "Tokoyami Towa", "Himemori Luna"]
	default = frozenset({})

class HololiveMemberExcludeList(OptionSet):
	"""Always exclude these Hololive Members
	
	Amelia Watson, Gawr Gura, Ninomae Inanis, Takanashi Kiara, Mori Calliope, Hakos Baelz, Ouro Kronii, Ceres Fauna, Nanashi Mumei
	Tsukumo Sana, IRyS, Shirakami Fubuki, Ookami Mio, Nekomata Okayu, Inugami Korone, Tokino Sora, AZki, Roboco-san, Hoshimachi Suisei
	Sakura Miko, Akai Haato, Yozora Mel, Natsuiro Matsuri, Aki Rosenthal, Yuzuki Choco, Oozora Subaru, Murasaki Shion, Nakiri Ayame
	Minato Aqua, Moona Hoshinova, Airani Iofifteen, Ayunda Risu, Kureiji Ollie, Pavolia Reine, Anya Melfissa, Kobo Kanaeru
	Kaela Kovalskia, Vestia Zeta, Usada Pekora, Shirogane Noel, Shiranui Flare, Houshou Marine, Kiryu Coco, Amane Kanata, Tsunomaki Watame
	Tokoyami Towa, Himemori Luna
	"""

	rich_text_doc = True
	display_name = "Hololive Member Exclude List"
	valid_keys = ["Amelia Watson", "Gawr Gura", "Ninomae Inanis", "Takanashi Kiara", "Mori Calliope", "Hakos Baelz",
	"Ouro Kronii", "Ceres Fauna", "Nanashi Mumei", "Tsukumo Sana", "IRyS", "Shirakami Fubuki", "Ookami Mio",
	"Nekomata Okayu", "Inugami Korone", "Tokino Sora", "AZki", "Roboco-san", "Hoshimachi Suisei", "Sakura Miko",
	"Akai Haato", "Yozora Mel", "Natsuiro Matsuri", "Aki Rosenthal", "Yuzuki Choco", "Oozora Subaru", "Murasaki Shion",
	"Nakiri Ayame", "Minato Aqua", "Moona Hoshinova", "Airani Iofifteen", "Ayunda Risu", "Kureiji Ollie", "Pavolia Reine",
	"Anya Melfissa", "Kobo Kanaeru", "Kaela Kovalskia", "Vestia Zeta", "Usada Pekora", "Shirogane Noel", "Shiranui Flare",
	"Houshou Marine", "Kiryu Coco", "Amane Kanata", "Tsunomaki Watame", "Tokoyami Towa", "Himemori Luna"]
	default = frozenset({})

class AchievementExcludeList(OptionSet):
	"""Achievement names in this list are excluded from being used
	"""

	rich_text_doc = True
	display_name = "Achievement Exclude List"
	valid_keys = ["Clear a Stage with Amelia Watson", "Reach Gachikoi with Amelia Watson", "Clear a Stage with Gawr Gura",
	"Reach Gachikoi with Gawr Gura", "Reach 10 minutes with Ninomae Inanis", "Clear a Stage with Ninomae Inanis",
	"Reach Gachikoi with Ninomae Inanis", "Reach 10 minutes with Takanashi Kiara", "Clear a Stage with Takanashi Kiara",
	"Reach Gachikoi with Takanashi Kiara", "Reach 10 minutes with Mori Calliope", "Clear a Stage with Mori Calliope",
	"Reach Gachikoi with Mori Calliope", "Reach 10 minutes with Hakos Baelz", "Clear a Stage with Hakos Baelz",
	"Reach Gachikoi with Hakos Baelz", "Clear a Stage with Ouro Kronii", "Reach Gachikoi with Ouro Kronii",
	"Clear a Stage with Ceres Fauna", "Reach Gachikoi with Ceres Fauna", "Clear a Stage with Nanashi Mumei",
	"Reach Gachikoi with Nanashi Mumei", "Reach 10 minutes with Tsukumo Sana", "Clear a Stage with Tsukumo Sana",
	"Reach Gachikoi with Tsukumo Sana", "Reach 10 minutes with IRyS", "Clear a Stage with IRyS",
	"Reach Gachikoi with IRyS", "Clear a Stage with Shirakami Fubuki", "Reach Gachikoi with Shirakami Fubuki",
	"Clear a Stage with Ookami Mio", "Reach Gachikoi with Ookami Mio", "Clear a Stage with Nekomata Okayu",
	"Reach Gachikoi with Nekomata Okayu", "Reach 10 minutes with Inugami Korone", "Clear a Stage with Inugami Korone",
	"Reach Gachikoi with Inugami Korone", "Clear a Stage with Tokino Sora", "Reach Gachikoi with Tokino Sora",
	"Clear a Stage with AZki", "Reach Gachikoi with AZki", "Clear a Stage with Roboco-san",
	"Reach Gachikoi with Roboco-san", "Clear a Stage with Hoshimachi Suisei", "Reach Gachikoi with Hoshimachi Suisei",
	"Clear a Stage with Sakura Miko", "Reach Gachikoi with Sakura Miko", "Clear a Stage with Akai Haato",
	"Reach Gachikoi with Akai Haato", "Clear a Stage with Yozora Mel", "Reach Gachikoi with Yozora Mel",
	"Clear a Stage with Natsuiro Matsuri", "Reach Gachikoi with Natsuiro Matsuri", "Clear a Stage with Aki Rosenthal",
	"Reach Gachikoi with Aki Rosenthal", "Clear a Stage with Yuzuki Choco", "Reach Gachikoi with Yuzuki Choco",
	"Clear a Stage with Oozora Subaru", "Reach Gachikoi with Oozora Subaru", "Reach 10 minutes with Murasaki Shion",
	"Clear a Stage with Murasaki Shion", "Reach Gachikoi with Murasaki Shion", "Clear a Stage with Nakiri Ayame",
	"Reach Gachikoi with Nakiri Ayame", "Clear a Stage with Minato Aqua", "Reach Gachikoi with Minato Aqua",
	"Clear a Stage with Moona Hoshinova", "Reach Gachikoi with Moona Hoshinova", "Clear a Stage with Airani Iofifteen",
	"Reach Gachikoi with Airani Iofifteen", "Clear a Stage with Ayunda Risu", "Reach Gachikoi with Ayunda Risu",
	"Clear a Stage with Kureiji Ollie", "Reach 10 minutes with Kureiji Ollie", "Reach Gachikoi with Kureiji Ollie",
	"Clear a Stage with Pavolia Reine", "Reach Gachikoi with Pavolia Reine", "Clear a Stage with Anya Melfissa",
	"Reach Gachikoi with Anya Melfissa", "Clear a Stage with Kobo Kanaeru", "Reach Gachikoi with Kobo Kanaeru",
	"Clear a Stage with Kaela Kovalskia", "Reach Gachikoi with Kaela Kovalskia", "Reach 10 minutes with Vestia Zeta",
	"Clear a Stage with Vestia Zeta", "Reach Gachikoi with Vestia Zeta", "Clear a Stage with Usada Pekora",
	"Reach Gachikoi with Usada Pekora", "Clear a Stage with Shirogane Noel", "Reach Gachikoi with Shirogane Noel",
	"Clear a Stage with Shiranui Flare", "Reach Gachikoi with Shiranui Flare", "Clear a Stage with Houshou Marine",
	"Reach Gachikoi with Houshou Marine", "Clear a Stage with Kiryu Coco", "Reach Gachikoi with Kiryu Coco",
	"Clear a Stage with Amane Kanata", "Reach Gachikoi with Amane Kanata", "Clear a Stage with Tsunomaki Watame",
	"Reach Gachikoi with Tsunomaki Watame", "Clear a Stage with Tokoyami Towa", "Reach Gachikoi with Tokoyami Towa",
	"Clear a Stage with Himemori Luna", "Reach Gachikoi with Himemori Luna", "Complete your first game", "Defeat Fubura",
	"Defeat the Boss of Stage 1", "Defeat the Boss of Stage 2", "Defeat the Boss of Stage 3", "Defeat the Boss of Stage 4",
	"Defeat the Boss of Stage 5", "Defeat the Boss of Stage 1 (Hard)", "Defeat the Boss of Stage 2 (Hard)",
	"Defeat the Boss of Stage 3 (Hard)", "Defeat the Boss of Stage 4 (Hard)", "Clear a stage in Time Mode",
	"Unlock all characters", "Unlock and use a character's special", "Destroy a Yagoo Statue", "Use an anvil",
	"Reach 10 minutes with Cutting Board or related weapons using certain characters", "Complete a stage using Plug-In Type Asacoco",
	"Have 5000 coins", "Have 1,000,000 coins", "Clear any stage while using Sake", "Reach level 50 in one game",
	"Reach level 100 in one game", "Defeat at least 5000 targets in a stage", "Be defeated while using Halu",
	"Eat over 50 hamburgers in one game", "Deal over 1000 damage in one attack", "Deal over 10000 damage in one attack",
	"Clear a game of Stage Mode without moving at all", "Lose after 10 minutes in a game", "Clear a game of Stage Mode without using Special after unlocking it",
	"Complete a stage while using Super Chatto Time", "Pet Bubba as Amelia Watson", "Get 4 Collab Weapons in 1 game",
	"Take a total of over 500 damage in one game", "Enhance a weapon once", "Defeat a Yagoo", "Defeat a Golden Yagoo",
	"Defeat a Silver Yagoo", "Be defeated by a Yagoo", "Open a Super Box", "Drop a super item", "Clear a stage in Hardcore Mode",
	"Get a weapon to +10 enhancements", "Clear with only your main weapon", "Fail enhancements 5 times in 1 run",
	"Fail a +1 > +2 enhancing", "Clear with Halu level 5", "Survive to 30 minutes with Halu level 5",
	"Defeat a 10 or 20-minute boss in under 10 seconds", "Leave a boss alive for 5 minutes or more",
	"Level up 5 times in a row in one second", "Complete the Armory", "Watch the credits to the end",
	"Get 100% crit chance in a single run", "Achieve 1m+ score in a single run", "Watch the TV for 10 seconds",
	"Don't take any damage for 5 minutes", "Go to Holo House", "Annoy another member", "Harvest a plant", "Catch a Shiny fish",
	"Steal a fish from another Holo member", "Cook a dish", "Get 10 combos in the fishing minigame", "Get 50 combos in the fishing minigame",
	"Catch at least one of every kind of fish", "Harvest at least one of every kind of crop", "Level a worker to their maximum level", "Get Manager Level 4",
	"Retire a Worker", "Collect 100,000 HoloCoins from workers at once", "Huh?", "Clear a stage with no items",
	"Use the Golden Hammer", "Clear stage mode without having any Character Skills (Fandom off)", "Choose the Haste Stat Up option 10 times when leveling up",
	"Wait out the entire 20 seconds on Iofi's special without drawing anything", "Clear a stage only choosing the first option when leveling up without rerolls",
	"Clear a Hard Stage without taking any damage from projectiles", "Clear a stage with Main Weapon at level 1 only",
	"Clear a (Hard) stage without taking any Healing Items", "Have over 500 HP in 1 run", "Enter the Usada Casino",
	"Win a Worker Race", "Win a Worker Fight", "Get 100,000 UsaChips", "Get a Pet in Holo House", "Lose in a Casino game with 0 UsaChips remaining",
	"Find 10 Fan Letters", "Get no questions wrong in Stage 4 (Hard)", "Win a Jackpot in slots", "Sell 10 Stamps in 1 run", "Reach 500% Pick Up Range",
	"Clear a Stage Mode run after dying 3 times with Chickens Feather", "Clear the Tower of Suffering", "Complete all achievements. Then go outside"]
	default = frozenset({})

class ItemPoolHololiveMemberCount(Range):
	"""
	The amount of hololive members in the item pool
	"""
	display_name = "Item Pool Hololive Member Count"
	range_start = 1
	range_end = 47
	default = 47

class StartingHololiveMemberCount(Range):
	"""
	The amount of hololive members you start with
	"""
	display_name = "Starting Hololive Member Count"
	range_start = 1
	range_end = 47
	default = 1

class StartingWeaponCount(Range):
	"""
	The amount of weapons you start with
	"""
	display_name = "Starting Weapon Count"
	range_start = 1
	range_end = 17
	default = 7

class StartingItemCount(Range):
	"""
	The amount of items you start with
	"""
	display_name = "Starting Item Count"
	range_start = 1
	range_end = 37
	default = 9

class EnableEasierStart(Toggle):
	"""
	Gives 1 attack, speed, and haste upgrade at the beginning
	"""

	display_name = "Enable Easier Start"

class AchievementCount(Range):
	"""
	The number of achievements that will be used as locations
	"""
	display_name = "Achievement Count"
	range_start = 0
	range_end = 201
	default = 30

class AllowStageClearRandomization(DefaultOnToggle):
	"""
	Allows for stage clear location to be randomized. If enabled and Stage Member goal is selected,
	only locations that have been randomized will be counted for the goal
	"""

	display_name = "Allow Stage Clear Randomization"

class ShopPriceMultiplier(Range):
	"""
	Multiplier for shop prices
	"""
	display_name = "Shop Price Multiplier"
	range_start = 10
	range_end = 1000
	default = 100

class EnableItemLevelLocations(DefaultOnToggle):
	"""
	If enabled, this will add a location for each unique weapon/item level
	"""

	display_name = "Enable Item Level Locations"

class EnableItemLevelCaps(Toggle):
	"""
	If enabled, this will add make every weapon/item have a progressive level cap item.
	This will automatically enable item level locations.
	"""

	display_name = "Enable Item Level Caps"

class EnableStartWithSpecial(DefaultOnToggle):
	"""
	If enabled, this will start you with special unlocked
	"""

	display_name = "Enable Start With Special"

class EnableSkillMainWeaponSpecialRandomization(Toggle):
	"""
	If enabled, this will randomize the skills, main weapon, and specials of all characters
	"""

	display_name = "(MAY CRASH) Enable Skill, Main Weapon, and Special randomization"

# We must now define a dataclass inheriting from PerGameCommonOptions that we put all our options in.
# This is in the format "option_name_in_snake_case: OptionClassName".
@dataclass
class HoloCureOptions(PerGameCommonOptions):
	end_goal: EndGoal
	grindy_checks: GrindyChecks
	enable_stage: EnableStage
	enable_holo_house_randomization: EnableHoloHouseRandomization
	enable_unique_enemy_checks: EnableUniqueEnemyChecks
#	enable_hard_stages: EnableHardStages
	hololive_member_include_list: HololiveMemberIncludeList
	hololive_member_exclude_list: HololiveMemberExcludeList
	hololive_member_goal: HololiveMemberGoal
	achievement_goal: AchievementGoal
	item_pool_hololive_member_count: ItemPoolHololiveMemberCount
	starting_hololive_member_count: StartingHololiveMemberCount
	starting_weapon_count: StartingWeaponCount
	starting_item_count: StartingItemCount
	enable_easier_start: EnableEasierStart
	achievement_count: AchievementCount
	allow_stage_clear_randomization: AllowStageClearRandomization
	shop_price_multiplier: ShopPriceMultiplier
	achievement_exclude_list: AchievementExcludeList
	enable_item_level_locations: EnableItemLevelLocations
	enable_item_level_caps: EnableItemLevelCaps
	enable_start_with_special: EnableStartWithSpecial
	enable_skill_main_weapon_special_randomization: EnableSkillMainWeaponSpecialRandomization


# If we want to group our options by similar type, we can do so as well. This looks nice on the website.
option_groups = [
	OptionGroup(
		"Gameplay Options",
		[EndGoal, GrindyChecks, EnableStage, EnableHoloHouseRandomization, EnableUniqueEnemyChecks, HololiveMemberIncludeList, HololiveMemberExcludeList, HololiveMemberGoal, AchievementGoal,
		ItemPoolHololiveMemberCount, StartingHololiveMemberCount, StartingWeaponCount, StartingItemCount, EnableEasierStart, AchievementCount, AllowStageClearRandomization, ShopPriceMultiplier,
		AchievementExcludeList, EnableItemLevelLocations, EnableItemLevelCaps, EnableStartWithSpecial, EnableSkillMainWeaponSpecialRandomization],
	),
]

# Finally, we can define some option presets if we want the player to be able to quickly choose a specific "mode".
option_presets = {
	"default": {
		"end_goal": EndGoal.option_stage,
		"grindy_checks": False,
		"enable_stage": True,
		"enable_holo_house_randomization": False,
		"enable_unique_enemy_checks": True,
		"starting_hololive_member_count": 1,
		"enable_easier_start": True,
		"achievement_count": 30,
	},
	"holoHouse": {
		"end_goal": EndGoal.option_shop,
		"grindy_checks": False,
		"enable_stage": False,
		"enable_holo_house_randomization": True,
		"enable_unique_enemy_checks": False,
	},
	"grind": {
		"end_goal": EndGoal.option_stage_hard,
		"grindy_checks": True,
		"enable_stage": True,
		"enable_holo_house_randomization": True,
		"enable_unique_enemy_checks": True,
	},
}
