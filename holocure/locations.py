from __future__ import annotations
from rule_builder.rules import Has, HasAll, HasAny, And, Rule, CanReachLocation, OptionFilter

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location, Region

import logging

from . import items

from .items import HoloCureItem

if TYPE_CHECKING:
	from .world import HoloCureWorld

from Options import OptionError
from .options import EndGoal, EnableItemLevelCaps

gachikoi_rule = Has("Fandom Shop Upgrade") & Has("Progressive Stage", 3) & Has("Progressive Stage (Hard)", 2)

def stage_rule_requirement(stage_num: int, is_hard_stage: bool) -> Rule:
	if not is_hard_stage:
		return Has("Progressive Stage", stage_num) & Has("ATK Progressive Shop Upgrade", stage_num) & Has("SPD Progressive Shop Upgrade", stage_num)
	else:
		return Has("Progressive Stage (Hard)", stage_num) & Has("ATK Progressive Shop Upgrade", stage_num + 4) & Has("SPD Progressive Shop Upgrade", stage_num + 4)

def item_level_requirement(item_name: str, level: int) -> Rule:
	return Has(item_name, options=[OptionFilter(EnableItemLevelCaps, 0)]) | Has("Progressive " + item_name, options=[OptionFilter(EnableItemLevelCaps, 1)], count=level)

# TODO: Should probably look into FromOption for RuleBuilder for shop prices

class LocationData:

	def __init__(self, location_id: int, location_name: str, region_name: str, character_name_list: list[str], required_items: Rule | None = None, count: int = 1):
		self.location_id = location_id
		self.location_name = location_name
		self.region_name = region_name
		self.character_name_list = character_name_list
		self.required_items = required_items
		self.count = count

location_data = [
	LocationData(1, "Clear a Stage with Amelia Watson", "Stage", ["Amelia Watson"], Has("Amelia Watson") & stage_rule_requirement(1, False)),
	LocationData(2, "Reach Gachikoi with Amelia Watson", "Grindy Stage", ["Amelia Watson"], Has("Amelia Watson") & gachikoi_rule),
	LocationData(3, "Clear a Stage with Gawr Gura", "Stage", ["Gawr Gura"], Has("Gawr Gura") & stage_rule_requirement(1, False)),
	LocationData(4, "Reach Gachikoi with Gawr Gura", "Grindy Stage", ["Gawr Gura"], Has("Gawr Gura") & gachikoi_rule),
	LocationData(5, "Reach 10 minutes with Ninomae Inanis", "Stage", ["Ninomae Inanis"], Has("Ninomae Inanis") & stage_rule_requirement(1, False)),
	LocationData(6, "Clear a Stage with Ninomae Inanis", "Stage", ["Ninomae Inanis"], Has("Ninomae Inanis") & stage_rule_requirement(1, False)),
	LocationData(7, "Reach Gachikoi with Ninomae Inanis", "Grindy Stage", ["Ninomae Inanis"], Has("Ninomae Inanis") & gachikoi_rule),
	LocationData(8, "Reach 10 minutes with Takanashi Kiara", "Stage", ["Takanashi Kiara"], Has("Takanashi Kiara") & stage_rule_requirement(1, False)),
	LocationData(9, "Clear a Stage with Takanashi Kiara", "Stage", ["Takanashi Kiara"], Has("Takanashi Kiara") & stage_rule_requirement(1, False)),
	LocationData(10, "Reach Gachikoi with Takanashi Kiara", "Grindy Stage", ["Takanashi Kiara"], Has("Takanashi Kiara") & gachikoi_rule),
	LocationData(11, "Reach 10 minutes with Mori Calliope", "Stage", ["Mori Calliope"], Has("Mori Calliope") & stage_rule_requirement(1, False)),
	LocationData(12, "Clear a Stage with Mori Calliope", "Stage", ["Mori Calliope"], Has("Mori Calliope") & stage_rule_requirement(1, False)),
	LocationData(13, "Reach Gachikoi with Mori Calliope", "Grindy Stage", ["Mori Calliope"], Has("Mori Calliope") & gachikoi_rule),
	LocationData(14, "Reach 10 minutes with Hakos Baelz", "Stage", ["Hakos Baelz"], Has("Hakos Baelz") & stage_rule_requirement(1, False)),
	LocationData(15, "Clear a Stage with Hakos Baelz", "Stage", ["Hakos Baelz"], Has("Hakos Baelz") & stage_rule_requirement(1, False)),
	LocationData(16, "Reach Gachikoi with Hakos Baelz", "Grindy Stage", ["Hakos Baelz"], Has("Hakos Baelz") & gachikoi_rule),
	LocationData(17, "Clear a Stage with Ouro Kronii", "Stage", ["Ouro Kronii"], Has("Ouro Kronii") & stage_rule_requirement(1, False)),
	LocationData(18, "Reach Gachikoi with Ouro Kronii", "Grindy Stage", ["Ouro Kronii"], Has("Ouro Kronii") & gachikoi_rule),
	LocationData(19, "Clear a Stage with Ceres Fauna", "Stage", ["Ceres Fauna"], Has("Ceres Fauna") & stage_rule_requirement(1, False)),
	LocationData(20, "Reach Gachikoi with Ceres Fauna", "Grindy Stage", ["Ceres Fauna"], Has("Ceres Fauna") & gachikoi_rule),
	LocationData(21, "Clear a Stage with Nanashi Mumei", "Stage", ["Nanashi Mumei"], Has("Nanashi Mumei") & stage_rule_requirement(1, False)),
	LocationData(22, "Reach Gachikoi with Nanashi Mumei", "Grindy Stage", ["Nanashi Mumei"], Has("Nanashi Mumei") & gachikoi_rule),
	LocationData(23, "Reach 10 minutes with Tsukumo Sana", "Stage", ["Tsukumo Sana"], Has("Tsukumo Sana") & stage_rule_requirement(1, False)),
	LocationData(24, "Clear a Stage with Tsukumo Sana", "Stage", ["Tsukumo Sana"], Has("Tsukumo Sana") & stage_rule_requirement(1, False)),
	LocationData(25, "Reach Gachikoi with Tsukumo Sana", "Grindy Stage", ["Tsukumo Sana"], Has("Tsukumo Sana") & gachikoi_rule),
	LocationData(26, "Reach 10 minutes with IRyS", "Stage", ["IRyS"], Has("IRyS") & stage_rule_requirement(1, False)),
	LocationData(27, "Clear a Stage with IRyS", "Stage", ["IRyS"], Has("IRyS") & stage_rule_requirement(1, False)),
	LocationData(28, "Reach Gachikoi with IRyS", "Grindy Stage", ["IRyS"], Has("IRyS") & gachikoi_rule),
	LocationData(29, "Clear a Stage with Shirakami Fubuki", "Stage", ["Shirakami Fubuki"], Has("Shirakami Fubuki") & stage_rule_requirement(1, False)),
	LocationData(30, "Reach Gachikoi with Shirakami Fubuki", "Grindy Stage", ["Shirakami Fubuki"], Has("Shirakami Fubuki") & gachikoi_rule),
	LocationData(31, "Clear a Stage with Ookami Mio", "Stage", ["Ookami Mio"], Has("Ookami Mio") & stage_rule_requirement(1, False)),
	LocationData(32, "Reach Gachikoi with Ookami Mio", "Grindy Stage", ["Ookami Mio"], Has("Ookami Mio") & gachikoi_rule),
	LocationData(33, "Clear a Stage with Nekomata Okayu", "Stage", ["Nekomata Okayu"], Has("Nekomata Okayu") & stage_rule_requirement(1, False)),
	LocationData(34, "Reach Gachikoi with Nekomata Okayu", "Grindy Stage", ["Nekomata Okayu"], Has("Nekomata Okayu") & gachikoi_rule),
	LocationData(35, "Reach 10 minutes with Inugami Korone", "Stage", ["Inugami Korone"], Has("Inugami Korone") & stage_rule_requirement(1, False)),
	LocationData(36, "Clear a Stage with Inugami Korone", "Stage", ["Inugami Korone"], Has("Inugami Korone") & stage_rule_requirement(1, False)),
	LocationData(37, "Reach Gachikoi with Inugami Korone", "Grindy Stage", ["Inugami Korone"], Has("Inugami Korone") & gachikoi_rule),
	LocationData(38, "Clear a Stage with Tokino Sora", "Stage", ["Tokino Sora"], Has("Tokino Sora") & stage_rule_requirement(1, False)),
	LocationData(39, "Reach Gachikoi with Tokino Sora", "Grindy Stage", ["Tokino Sora"], Has("Tokino Sora") & gachikoi_rule),
	LocationData(40, "Clear a Stage with AZki", "Stage", ["AZki"], Has("AZki") & stage_rule_requirement(1, False)),
	LocationData(41, "Reach Gachikoi with AZki", "Grindy Stage", ["AZki"], Has("AZki") & gachikoi_rule),
	LocationData(42, "Clear a Stage with Roboco-san", "Stage", ["Roboco-san"], Has("Roboco-san") & stage_rule_requirement(1, False)),
	LocationData(43, "Reach Gachikoi with Roboco-san", "Grindy Stage", ["Roboco-san"], Has("Roboco-san") & gachikoi_rule),
	LocationData(44, "Clear a Stage with Hoshimachi Suisei", "Stage", ["Hoshimachi Suisei"], Has("Hoshimachi Suisei") & stage_rule_requirement(1, False)),
	LocationData(45, "Reach Gachikoi with Hoshimachi Suisei", "Grindy Stage", ["Hoshimachi Suisei"], Has("Hoshimachi Suisei") & gachikoi_rule),
	LocationData(46, "Clear a Stage with Sakura Miko", "Stage", ["Sakura Miko"], Has("Sakura Miko") & stage_rule_requirement(1, False)),
	LocationData(47, "Reach Gachikoi with Sakura Miko", "Grindy Stage", ["Sakura Miko"], Has("Sakura Miko") & gachikoi_rule),
	LocationData(48, "Clear a Stage with Akai Haato", "Stage", ["Akai Haato"], Has("Akai Haato") & stage_rule_requirement(1, False)),
	LocationData(49, "Reach Gachikoi with Akai Haato", "Grindy Stage", ["Akai Haato"], Has("Akai Haato") & gachikoi_rule),
	LocationData(50, "Clear a Stage with Yozora Mel", "Stage", ["Yozora Mel"], Has("Yozora Mel") & stage_rule_requirement(1, False)),
	LocationData(51, "Reach Gachikoi with Yozora Mel", "Grindy Stage", ["Yozora Mel"], Has("Yozora Mel") & gachikoi_rule),
	LocationData(52, "Clear a Stage with Natsuiro Matsuri", "Stage", ["Natsuiro Matsuri"], Has("Natsuiro Matsuri") & stage_rule_requirement(1, False)),
	LocationData(53, "Reach Gachikoi with Natsuiro Matsuri", "Grindy Stage", ["Natsuiro Matsuri"], Has("Natsuiro Matsuri") & gachikoi_rule),
	LocationData(54, "Clear a Stage with Aki Rosenthal", "Stage", ["Aki Rosenthal"], Has("Aki Rosenthal") & stage_rule_requirement(1, False)),
	LocationData(55, "Reach Gachikoi with Aki Rosenthal", "Grindy Stage", ["Aki Rosenthal"], Has("Aki Rosenthal") & gachikoi_rule),
	LocationData(56, "Clear a Stage with Yuzuki Choco", "Stage", ["Yuzuki Choco"], Has("Yuzuki Choco") & stage_rule_requirement(1, False)),
	LocationData(57, "Reach Gachikoi with Yuzuki Choco", "Grindy Stage", ["Yuzuki Choco"], Has("Yuzuki Choco") & gachikoi_rule),
	LocationData(58, "Clear a Stage with Oozora Subaru", "Stage", ["Oozora Subaru"], Has("Oozora Subaru") & stage_rule_requirement(1, False)),
	LocationData(59, "Reach Gachikoi with Oozora Subaru", "Grindy Stage", ["Oozora Subaru"], Has("Oozora Subaru") & gachikoi_rule),
	LocationData(60, "Reach 10 minutes with Murasaki Shion", "Stage", ["Murasaki Shion"], Has("Murasaki Shion") & stage_rule_requirement(1, False)),
	LocationData(61, "Clear a Stage with Murasaki Shion", "Stage", ["Murasaki Shion"], Has("Murasaki Shion") & stage_rule_requirement(1, False)),
	LocationData(62, "Reach Gachikoi with Murasaki Shion", "Grindy Stage", ["Murasaki Shion"], Has("Murasaki Shion") & gachikoi_rule),
	LocationData(63, "Clear a Stage with Nakiri Ayame", "Stage", ["Nakiri Ayame"], Has("Nakiri Ayame") & stage_rule_requirement(1, False)),
	LocationData(64, "Reach Gachikoi with Nakiri Ayame", "Grindy Stage", ["Nakiri Ayame"], Has("Nakiri Ayame") & gachikoi_rule),
	LocationData(65, "Clear a Stage with Minato Aqua", "Stage", ["Minato Aqua"], Has("Minato Aqua") & stage_rule_requirement(1, False)),
	LocationData(66, "Reach Gachikoi with Minato Aqua", "Grindy Stage", ["Minato Aqua"], Has("Minato Aqua") & gachikoi_rule),
	LocationData(67, "Clear a Stage with Moona Hoshinova", "Stage", ["Moona Hoshinova"], Has("Moona Hoshinova") & stage_rule_requirement(1, False)),
	LocationData(68, "Reach Gachikoi with Moona Hoshinova", "Grindy Stage", ["Moona Hoshinova"], Has("Moona Hoshinova") & gachikoi_rule),
	LocationData(69, "Clear a Stage with Airani Iofifteen", "Stage", ["Airani Iofifteen"], Has("Airani Iofifteen") & stage_rule_requirement(1, False)),
	LocationData(70, "Reach Gachikoi with Airani Iofifteen", "Grindy Stage", ["Airani Iofifteen"], Has("Airani Iofifteen") & gachikoi_rule),
	LocationData(71, "Clear a Stage with Ayunda Risu", "Stage", ["Ayunda Risu"], Has("Ayunda Risu") & stage_rule_requirement(1, False)),
	LocationData(72, "Reach Gachikoi with Ayunda Risu", "Grindy Stage", ["Ayunda Risu"], Has("Ayunda Risu") & gachikoi_rule),
	LocationData(73, "Clear a Stage with Kureiji Ollie", "Stage", ["Kureiji Ollie"], Has("Kureiji Ollie") & stage_rule_requirement(1, False)),
	LocationData(74, "Reach 10 minutes with Kureiji Ollie", "Stage", ["Kureiji Ollie"], Has("Kureiji Ollie") & stage_rule_requirement(1, False)),
	LocationData(75, "Reach Gachikoi with Kureiji Ollie", "Grindy Stage", ["Kureiji Ollie"], Has("Kureiji Ollie") & gachikoi_rule),
	LocationData(76, "Clear a Stage with Pavolia Reine", "Stage", ["Pavolia Reine"], Has("Pavolia Reine") & stage_rule_requirement(1, False)),
	LocationData(77, "Reach Gachikoi with Pavolia Reine", "Grindy Stage", ["Pavolia Reine"], Has("Pavolia Reine") & gachikoi_rule),
	LocationData(78, "Clear a Stage with Anya Melfissa", "Stage", ["Anya Melfissa"], Has("Anya Melfissa") & stage_rule_requirement(1, False)),
	LocationData(79, "Reach Gachikoi with Anya Melfissa", "Grindy Stage", ["Anya Melfissa"], Has("Anya Melfissa") & gachikoi_rule),
	LocationData(80, "Clear a Stage with Kobo Kanaeru", "Stage", ["Kobo Kanaeru"], Has("Kobo Kanaeru") & stage_rule_requirement(1, False)),
	LocationData(81, "Reach Gachikoi with Kobo Kanaeru", "Grindy Stage", ["Kobo Kanaeru"], Has("Kobo Kanaeru") & gachikoi_rule),
	LocationData(82, "Clear a Stage with Kaela Kovalskia", "Stage", ["Kaela Kovalskia"], Has("Kaela Kovalskia") & stage_rule_requirement(1, False)),
	LocationData(83, "Reach Gachikoi with Kaela Kovalskia", "Grindy Stage", ["Kaela Kovalskia"], Has("Kaela Kovalskia") & gachikoi_rule),
	LocationData(84, "Reach 10 minutes with Vestia Zeta", "Stage", ["Vestia Zeta"], Has("Vestia Zeta") & stage_rule_requirement(1, False)),
	LocationData(85, "Clear a Stage with Vestia Zeta", "Stage", ["Vestia Zeta"], Has("Vestia Zeta") & stage_rule_requirement(1, False)),
	LocationData(86, "Reach Gachikoi with Vestia Zeta", "Grindy Stage", ["Vestia Zeta"], Has("Vestia Zeta") & gachikoi_rule),
	LocationData(87, "Clear a Stage with Usada Pekora", "Stage", ["Usada Pekora"], Has("Usada Pekora") & stage_rule_requirement(1, False)),
	LocationData(88, "Reach Gachikoi with Usada Pekora", "Grindy Stage", ["Usada Pekora"], Has("Usada Pekora") & gachikoi_rule),
	LocationData(89, "Clear a Stage with Shirogane Noel", "Stage", ["Shirogane Noel"], Has("Shirogane Noel") & stage_rule_requirement(1, False)),
	LocationData(90, "Reach Gachikoi with Shirogane Noel", "Grindy Stage", ["Shirogane Noel"], Has("Shirogane Noel") & gachikoi_rule),
	LocationData(91, "Clear a Stage with Shiranui Flare", "Stage", ["Shiranui Flare"], Has("Shiranui Flare") & stage_rule_requirement(1, False)),
	LocationData(92, "Reach Gachikoi with Shiranui Flare", "Grindy Stage", ["Shiranui Flare"], Has("Shiranui Flare") & gachikoi_rule),
	LocationData(93, "Clear a Stage with Houshou Marine", "Stage", ["Houshou Marine"], Has("Houshou Marine") & stage_rule_requirement(1, False)),
	LocationData(94, "Reach Gachikoi with Houshou Marine", "Grindy Stage", ["Houshou Marine"], Has("Houshou Marine") & gachikoi_rule),
	LocationData(95, "Clear a Stage with Kiryu Coco", "Stage", ["Kiryu Coco"], Has("Kiryu Coco") & stage_rule_requirement(1, False)),
	LocationData(96, "Reach Gachikoi with Kiryu Coco", "Grindy Stage", ["Kiryu Coco"], Has("Kiryu Coco") & gachikoi_rule),
	LocationData(97, "Clear a Stage with Amane Kanata", "Stage", ["Amane Kanata"], Has("Amane Kanata") & stage_rule_requirement(1, False)),
	LocationData(98, "Reach Gachikoi with Amane Kanata", "Grindy Stage", ["Amane Kanata"], Has("Amane Kanata") & gachikoi_rule),
	LocationData(99, "Clear a Stage with Tsunomaki Watame", "Stage", ["Tsunomaki Watame"], Has("Tsunomaki Watame") & stage_rule_requirement(1, False)),
	LocationData(100, "Reach Gachikoi with Tsunomaki Watame", "Grindy Stage", ["Tsunomaki Watame"], Has("Tsunomaki Watame") & gachikoi_rule),
	LocationData(101, "Clear a Stage with Tokoyami Towa", "Stage", ["Tokoyami Towa"], Has("Tokoyami Towa") & stage_rule_requirement(1, False)),
	LocationData(102, "Reach Gachikoi with Tokoyami Towa", "Grindy Stage", ["Tokoyami Towa"], Has("Tokoyami Towa") & gachikoi_rule),
	LocationData(103, "Clear a Stage with Himemori Luna", "Stage", ["Himemori Luna"], Has("Himemori Luna") & stage_rule_requirement(1, False)),
	LocationData(104, "Reach Gachikoi with Himemori Luna", "Grindy Stage", ["Himemori Luna"], Has("Himemori Luna") & gachikoi_rule),
	LocationData(105, "Complete your first game", "Stage", []),
	LocationData(106, "Defeat Fubura", "Stage 1", []),
	LocationData(107, "Defeat the Boss of Stage 1", "Stage 1", [], stage_rule_requirement(1, False)),
	LocationData(108, "Defeat the Boss of Stage 2", "Stage 2", [], stage_rule_requirement(2, False)),
	LocationData(109, "Defeat the Boss of Stage 3", "Stage 3", [], stage_rule_requirement(3, False)),
	LocationData(110, "Defeat the Boss of Stage 4", "Stage 4", [], stage_rule_requirement(4, False)),
	LocationData(111, "Defeat the Boss of Stage 5", "Stage 5", [], stage_rule_requirement(5, False)),
	LocationData(112, "Defeat the Boss of Stage 1 (Hard)", "Stage 1 (Hard)", [], stage_rule_requirement(1, True)),
	LocationData(113, "Defeat the Boss of Stage 2 (Hard)", "Stage 2 (Hard)", [], stage_rule_requirement(2, True)),
	LocationData(114, "Defeat the Boss of Stage 3 (Hard)", "Stage 3 (Hard)", [], stage_rule_requirement(3, True)),
	LocationData(115, "Defeat the Boss of Stage 4 (Hard)", "Stage 4 (Hard)", [], stage_rule_requirement(4, True)),
	LocationData(116, "Clear a stage in Time Mode", "Time Mode", []),
	LocationData(117, "Unlock all characters", "Menu", ["All"], HasAll("Amelia Watson", "Gawr Gura", "Ninomae Inanis", "Takanashi Kiara", "Mori Calliope", "Hakos Baelz", "Ouro Kronii", "Ceres Fauna", "Nanashi Mumei", "Tsukumo Sana", "IRyS", "Shirakami Fubuki", "Ookami Mio", "Nekomata Okayu", "Inugami Korone", "Tokino Sora", "AZki", "Roboco-san", "Hoshimachi Suisei", "Sakura Miko", "Akai Haato", "Yozora Mel", "Natsuiro Matsuri", "Aki Rosenthal", "Yuzuki Choco", "Oozora Subaru", "Murasaki Shion", "Nakiri Ayame", "Minato Aqua", "Moona Hoshinova", "Airani Iofifteen", "Ayunda Risu", "Kureiji Ollie", "Pavolia Reine", "Anya Melfissa", "Kobo Kanaeru", "Kaela Kovalskia", "Vestia Zeta", "Usada Pekora", "Shirogane Noel", "Shiranui Flare", "Houshou Marine", "Kiryu Coco", "Amane Kanata", "Tsunomaki Watame", "Tokoyami Towa", "Himemori Luna")),
	LocationData(118, "Unlock and use a character's special", "Stage", [], Has("Special Attack Shop Upgrade")),
	LocationData(119, "Destroy a Yagoo Statue", "Stage", []),
	LocationData(120, "Use an anvil", "Stage", [], item_level_requirement("Credit Card", 1)),
	LocationData(121, "Reach 10 minutes with Cutting Board or related weapons using certain characters", "Stage", ["Amane Kanata", "Gawr Gura", "Hoshimachi Suisei", "Kobo Kanaeru", "Kureiji Ollie", "Murasaki Shion", "Natsuiro Matsuri", "Ninomae Inanis"], And(item_level_requirement("Cutting Board", 1), HasAny("Amane Kanata", "Gawr Gura", "Hoshimachi Suisei", "Kobo Kanaeru", "Kureiji Ollie", "Murasaki Shion", "Natsuiro Matsuri", "Ninomae Inanis"))),
	LocationData(122, "Complete a stage using Plug-In Type Asacoco", "Stage", [], item_level_requirement("Plug Type Asacoco", 1)),
	LocationData(123, "Have 5000 coins", "Menu", []),
	LocationData(124, "Have 1,000,000 coins", "Menu", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)) | And(item_level_requirement("Super Chatto Time!", 1), Has("Money Gain Up Progressive Shop Upgrade", 8), Has("Progressive Stage (Hard)", 4))),
	LocationData(125, "Clear any stage while using Sake", "Stage", [], item_level_requirement("Sake", 1)),
	LocationData(126, "Reach level 50 in one game", "Stage", [], And(item_level_requirement("Study Glasses", 1), Has("EXP Gain Up Progressive Shop Upgrade"))),
	LocationData(127, "Reach level 100 in one game", "Stage", [], And(item_level_requirement("Study Glasses", 1), Has("EXP Gain Up Progressive Shop Upgrade", 5))),
	LocationData(128, "Defeat at least 5000 targets in a stage", "Stage", [], And(Has("Marketing Up Progressive Shop Upgrade", 5), item_level_requirement("Halu", 1))),
	LocationData(129, "Be defeated while using Halu", "Stage", [], item_level_requirement("Halu", 1)),
	LocationData(130, "Eat over 50 hamburgers in one game", "Stage", [], item_level_requirement("Uber Sheep", 1)),
	LocationData(131, "Deal over 1000 damage in one attack", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 3), item_level_requirement("Gorilla's Paw", 1))),
	LocationData(132, "Deal over 10000 damage in one attack", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 8), item_level_requirement("Gorilla's Paw", 1))),
	LocationData(133, "Clear a game of Stage Mode without moving at all", "Stage", [], And(item_level_requirement("Breastplate", 1), item_level_requirement("Membership", 1))),
	LocationData(134, "Lose after 10 minutes in a game", "Stage", []),
	LocationData(135, "Clear a game of Stage Mode without using Special after unlocking it", "Stage", [], Has("Special Attack Shop Upgrade")),
	LocationData(136, "Complete a stage while using Super Chatto Time", "Stage", [], item_level_requirement("Super Chatto Time!", 1)),
	LocationData(137, "Pet Bubba as Amelia Watson", "Stage", ["Amelia Watson"], Has("Amelia Watson")),
	LocationData(138, "Get 4 Collab Weapons in 1 game", "Stage", [], And(Has("EXP Gain Up Progressive Shop Upgrade", 5), Has("Enhancement Rate Up Progressive Shop Upgrade", 5), item_level_requirement("Blacksmith's Gear", 1), item_level_requirement("Credit Card", 1))),
	LocationData(139, "Take a total of over 500 damage in one game", "Stage", [], And(item_level_requirement("Breastplate", 1), item_level_requirement("Membership", 1))),
	LocationData(140, "Enhance a weapon once", "Stage", [], item_level_requirement("Credit Card", 1)),
	LocationData(141, "Defeat a Yagoo", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 8), item_level_requirement("Gorilla's Paw", 1), Has("EXP Gain Up Progressive Shop Upgrade", 3), Has("Marketing Up Progressive Shop Upgrade", 3))),
	LocationData(142, "Defeat a Golden Yagoo", "Stage", [], Has("Haste Up Progressive Shop Upgrade", 4)),
	LocationData(143, "Defeat a Silver Yagoo", "Stage", [], Has("Haste Up Progressive Shop Upgrade", 2) & Has("Stamps Shop Upgrade")),
	LocationData(144, "Be defeated by a Yagoo", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 8), item_level_requirement("Gorilla's Paw", 1), Has("EXP Gain Up Progressive Shop Upgrade", 3), Has("Marketing Up Progressive Shop Upgrade", 3))),
	LocationData(145, "Open a Super Box", "Stage", [], stage_rule_requirement(4, True)),
	LocationData(146, "Drop a super item", "Stage", [], stage_rule_requirement(4, True)),
	LocationData(147, "Clear a stage in Hardcore Mode", "Stage", [], item_level_requirement("Body Pillow", 1) & And(Has("ATK Progressive Shop Upgrade", 8), item_level_requirement("Gorilla's Paw", 1), Has("EXP Gain Up Progressive Shop Upgrade", 3), Has("Marketing Up Progressive Shop Upgrade", 3))),
	LocationData(148, "Get a weapon to +10 enhancements", "Stage", [], And(Has("Enhancement Rate Up Progressive Shop Upgrade", 5), item_level_requirement("Blacksmith's Gear", 1), item_level_requirement("Credit Card", 1))),
	LocationData(149, "Clear with only your main weapon", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 5), Has("SPD Progressive Shop Upgrade", 5), Has("Haste Up Progressive Shop Upgrade", 3))),
	LocationData(150, "Fail enhancements 5 times in 1 run", "Stage", [], item_level_requirement("Blacksmith's Gear", 1) & item_level_requirement("Credit Card", 1)),
	LocationData(151, "Fail a +1 > +2 enhancing", "Stage", [], item_level_requirement("Credit Card", 1)),
	LocationData(152, "Clear with Halu level 5", "Stage", [], item_level_requirement("Halu", 1) & And(Has("ATK Progressive Shop Upgrade", 5), item_level_requirement("Gorilla's Paw", 1), Has("EXP Gain Up Progressive Shop Upgrade", 2), Has("Marketing Up Progressive Shop Upgrade", 2))),
	LocationData(153, "Survive to 30 minutes with Halu level 5", "Stage", [], item_level_requirement("Halu", 1) & And(Has("ATK Progressive Shop Upgrade", 8), item_level_requirement("Gorilla's Paw", 1), Has("EXP Gain Up Progressive Shop Upgrade", 3), Has("Marketing Up Progressive Shop Upgrade", 3))),
	LocationData(154, "Defeat a 10 or 20-minute boss in under 10 seconds", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 8), item_level_requirement("Gorilla's Paw", 1), Has("EXP Gain Up Progressive Shop Upgrade", 3), Has("Marketing Up Progressive Shop Upgrade", 3))),
	LocationData(155, "Leave a boss alive for 5 minutes or more", "Stage", [], Has("SPD Progressive Shop Upgrade", 5)),
	LocationData(156, "Level up 5 times in a row in one second", "Stage", [], item_level_requirement("Study Glasses", 1)),
	LocationData(157, "Complete the Armory", "Stage", [], item_level_requirement("Wamy Water", 1) & item_level_requirement("Psycho Axe", 1) & item_level_requirement("X-Potato", 1) & item_level_requirement("Bounce Ball", 1) & item_level_requirement("Sausage", 1) & item_level_requirement("Glowstick", 1) & item_level_requirement("Spider Cooking", 1) & item_level_requirement("Plug Type Asacoco", 1) & item_level_requirement("BL Book", 1) & item_level_requirement("Elite Lava Bucket", 1) & item_level_requirement("Holo Bomb", 1) & item_level_requirement("Cutting Board", 1) & item_level_requirement("Fan Beam", 1) & item_level_requirement("Idol Song", 1) & item_level_requirement("CEO's Tears", 1) & item_level_requirement("EN's Curse", 1) & item_level_requirement("Owl Dagger", 1) & item_level_requirement("Energy Drink", 1) & item_level_requirement("Plushie", 1) & item_level_requirement("Limiter", 1) & item_level_requirement("Beetle", 1) & item_level_requirement("Kusogaki Shackles", 1) & item_level_requirement("Ninja Headband", 1) & item_level_requirement("Chicken's Feather", 1) & item_level_requirement("Raven Feather", 1) & item_level_requirement("Body Pillow", 1) & item_level_requirement("Full Meal", 1) & item_level_requirement("Piki Piki Piman", 1) & item_level_requirement("Nurse's Horn", 1) & item_level_requirement("Headphones", 1) & item_level_requirement("Uber Sheep", 1) & item_level_requirement("Knightly Milk", 1) & item_level_requirement("Sake", 1) & item_level_requirement("Face Mask", 1) & item_level_requirement("Credit Card", 1) & item_level_requirement("Gorilla's Paw", 1) & item_level_requirement("Super Chatto Time!", 1) & item_level_requirement("Halu", 1) & item_level_requirement("Injection Type Asacoco", 1) & item_level_requirement("Idol Costume", 1) & item_level_requirement("GWS Pill", 1) & item_level_requirement("Just Bandage", 1) & item_level_requirement("Breastplate", 1) & item_level_requirement("Study Glasses", 1) & item_level_requirement("Blacksmith's Gear", 1) & item_level_requirement("Hope Soda", 1) & item_level_requirement("Stolen Piggy Bank", 1) & item_level_requirement("Candy Kingdom Sweets", 1) & item_level_requirement("Researcher's Coat", 1) & item_level_requirement("Membership", 1) & item_level_requirement("Devil Hat", 1) & item_level_requirement("Focus Shades", 1) & item_level_requirement("Corporation Pin", 1) & item_level_requirement("Promise Tiara", 1)),
	LocationData(158, "Watch the credits to the end", "Menu", []),
	LocationData(159, "Get 100% crit chance in a single run", "Stage", [], And(item_level_requirement("Study Glasses", 1), Has("Crit Progressive Shop Upgrade", 3))),
	LocationData(160, "Achieve 1m+ score in a single run", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 5), Has("SPD Progressive Shop Upgrade", 5), Has("Haste Up Progressive Shop Upgrade", 3))),
	LocationData(161, "Watch the TV for 10 seconds", "Stage 2", []),
	LocationData(162, "Don't take any damage for 5 minutes", "Stage", [], Has("SPD Progressive Shop Upgrade", 5)),
	LocationData(163, "Go to Holo House", "HoloHouse", []),
	LocationData(164, "Annoy another member", "HoloHouse", []),
	LocationData(165, "Harvest a plant", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed")),
	LocationData(166, "Catch a Shiny fish", "HoloHouse", [], Has("Progressive Rod", 5)),
	LocationData(167, "Steal a fish from another Holo member", "HoloHouse", []),
	LocationData(168, "Cook a dish", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed")),
	LocationData(169, "Get 10 combos in the fishing minigame", "HoloHouse", []),
	LocationData(170, "Get 50 combos in the fishing minigame", "HoloHouse", []),
	LocationData(171, "Catch at least one of every kind of fish", "HoloHouse", [], Has("Progressive Rod", 4)),
	LocationData(172, "Harvest at least one of every kind of crop", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Tomato Seed") & Has("Potato Seed") & Has("Rice Seed") & Has("Onion Seed") & Has("Carrot Seed") & Has("Green Bean Seed") & Has("Pepper Seed") & Has("Strawberry Seed") & Has("Corn Seed") & Has("Radish Seed") & Has("Garlic Seed")),
	LocationData(173, "Level a worker to their maximum level", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Progressive Rod", 3) & Has("Wheat Seed") & Has("Tomato Seed") & Has("Potato Seed") & Has("Rice Seed") & Has("Onion Seed") & Has("Carrot Seed")),
	LocationData(174, "Get Manager Level 4", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Progressive Rod", 3) & Has("Wheat Seed") & Has("Tomato Seed") & Has("Potato Seed") & Has("Rice Seed") & Has("Onion Seed") & Has("Carrot Seed")),
	LocationData(175, "Retire a Worker", "HoloHouse", []),
	LocationData(176, "Collect 100,000 HoloCoins from workers at once", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Progressive Rod") & Has("Wheat Seed") & Has("Tomato Seed") & Has("Potato Seed")),
	LocationData(177, "Huh?", "HoloHouse", []),
	LocationData(178, "Clear a stage with no items", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 5), Has("SPD Progressive Shop Upgrade", 5), Has("Haste Up Progressive Shop Upgrade", 5))),
	LocationData(179, "Use the Golden Hammer", "Stage", [], (item_level_requirement("Fan Beam", 7) & item_level_requirement("Plug Type Asacoco", 7) & item_level_requirement("Gorilla's Paw", 3)) | (item_level_requirement("Glowstick", 7) & item_level_requirement("Idol Song", 7) & item_level_requirement("Idol Costume", 5)) | (item_level_requirement("Elite Lava Bucket", 7) & item_level_requirement("Spider Cooking", 7) & item_level_requirement("Uber Sheep", 5)) | (item_level_requirement("Glowstick", 7) & item_level_requirement("Wamy Water", 7) & item_level_requirement("Sake", 3)) | (item_level_requirement("BL Book", 7) & item_level_requirement("Psycho Axe", 7) & item_level_requirement("Hope Soda", 5))),
	LocationData(180, "Clear stage mode without having any Character Skills (Fandom off)", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 3), Has("SPD Progressive Shop Upgrade", 3), Has("Haste Up Progressive Shop Upgrade", 2))),
	LocationData(181, "Choose the Haste Stat Up option 10 times when leveling up", "Stage", [], item_level_requirement("Study Glasses", 1) & item_level_requirement("Blacksmith's Gear", 1) & item_level_requirement("Credit Card", 1)),
	LocationData(182, "Wait out the entire 20 seconds on Iofi's special without drawing anything", "Stage", ["Airani Iofifteen"], Has("Airani Iofifteen") & Has("Special Attack Shop Upgrade")),
	LocationData(183, "Clear a stage only choosing the first option when leveling up without rerolls", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 5), Has("SPD Progressive Shop Upgrade", 5), Has("Haste Up Progressive Shop Upgrade", 5))),
	LocationData(184, "Clear a Hard Stage without taking any damage from projectiles", "Stage", [], stage_rule_requirement(1, True)),
	LocationData(185, "Clear a stage with Main Weapon at level 1 only", "Stage", [], And(Has("ATK Progressive Shop Upgrade", 5), Has("SPD Progressive Shop Upgrade", 5), Has("Haste Up Progressive Shop Upgrade", 3))),
	LocationData(186, "Clear a (Hard) stage without taking any Healing Items", "Stage", [], stage_rule_requirement(1, True)),
	LocationData(187, "Have over 500 HP in 1 run", "Stage", [], And(Has("Max HP Progressive Shop Upgrade", 10), item_level_requirement("Study Glasses", 1))),
	LocationData(188, "Enter the Usada Casino", "HoloHouse", []),
	LocationData(189, "Win a Worker Race", "HoloHouse", []),
	LocationData(190, "Win a Worker Fight", "HoloHouse", []),
	LocationData(191, "Get 100,000 UsaChips", "HoloHouse", []),
	LocationData(192, "Get a Pet in Holo House", "HoloHouse", []),
	LocationData(193, "Lose in a Casino game with 0 UsaChips remaining", "HoloHouse", []),
	LocationData(194, "Find 10 Fan Letters", "Stage", [], Has("Fan Letters Shop Upgrade")),
	LocationData(195, "Get no questions wrong in Stage 4 (Hard)", "Stage 4 (Hard)", [], stage_rule_requirement(4, True)),
	LocationData(196, "Win a Jackpot in slots", "HoloHouse", []),
	LocationData(197, "Sell 10 Stamps in 1 run", "Stage", [], Has("Stamps Shop Upgrade")),
	LocationData(198, "Reach 500% Pick Up Range", "Stage", [], Has("Pick Up Range Progressive Shop Upgrade", 5) & item_level_requirement("Limiter", 3)),
	LocationData(199, "Clear a Stage Mode run after dying 3 times with Chickens Feather", "Stage", [], item_level_requirement("Chicken's Feather", 3)),
	LocationData(200, "Clear the Tower of Suffering", "Grindy HoloHouse", [], Has("HoloHouse")),
	LocationData(201, "Complete all achievements. Then go outside", "Grindy Stage", ["All"], Has("Progressive Stage", 4) & Has("Progressive Stage (Hard)", 4)),
	LocationData(202, "Special Attack Shop Upgrade", "Shop", []),
	LocationData(203, "Growth Shop Upgrade 1", "Shop", []),
	LocationData(204, "Growth Shop Upgrade 2", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 3)) & Has("Money Gain Up Progressive Shop Upgrade", 5) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(205, "Growth Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(206, "Reroll Shop Upgrade 1", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(207, "Reroll Shop Upgrade 2", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(208, "Reroll Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(209, "Reroll Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 3)) & Has("Money Gain Up Progressive Shop Upgrade", 5) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(210, "Reroll Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 6) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(211, "Reroll Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 6) & Has("Progressive Pickaxe", 6)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 8) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(212, "Reroll Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 9) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(213, "Reroll Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(214, "Reroll Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(215, "Reroll Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(216, "Eliminate Shop Upgrade 1", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(217, "Eliminate Shop Upgrade 2", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(218, "Eliminate Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(219, "Eliminate Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 3)) & Has("Money Gain Up Progressive Shop Upgrade", 5) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(220, "Eliminate Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 6) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(221, "Eliminate Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 6) & Has("Progressive Pickaxe", 6)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 8) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(222, "Eliminate Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 9) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(223, "Eliminate Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(224, "Eliminate Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(225, "Eliminate Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(226, "Hold Shop Upgrade 1", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(227, "Hold Shop Upgrade 2", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 3)) & Has("Money Gain Up Progressive Shop Upgrade", 5) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(228, "Hold Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 6) & Has("Progressive Pickaxe", 6)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 8) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(229, "Hold Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(230, "Hold Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(231, "Customize Shop Upgrade", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(232, "Supports Shop Upgrade", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(233, "Material Find Shop Upgrade", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(234, "Stamps Shop Upgrade", "Shop", []),
	LocationData(235, "Enchantments Shop Upgrade", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(236, "Fandom Shop Upgrade", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(237, "Fan Letters Shop Upgrade", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(238, "Max HP Shop Upgrade 1", "Shop", []),
	LocationData(239, "Max HP Shop Upgrade 2", "Shop", []),
	LocationData(240, "Max HP Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(241, "Max HP Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(242, "Max HP Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(243, "Max HP Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 6) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(244, "Max HP Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 9) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(245, "Max HP Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(246, "Max HP Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(247, "Max HP Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(248, "ATK Up Shop Upgrade 1", "Shop", []),
	LocationData(249, "ATK Up Shop Upgrade 2", "Shop", []),
	LocationData(250, "ATK Up Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(251, "ATK Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & Has("Stamps Shop Upgrade"))),
	LocationData(252, "ATK Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 2)) & Has("Money Gain Up Progressive Shop Upgrade", 4) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(253, "ATK Up Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 9) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(254, "ATK Up Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(255, "ATK Up Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(256, "ATK Up Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(257, "ATK Up Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(258, "SPD Up Shop Upgrade 1", "Shop", []),
	LocationData(259, "SPD Up Shop Upgrade 2", "Shop", []),
	LocationData(260, "SPD Up Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(261, "SPD Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(262, "SPD Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(263, "SPD Up Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 6) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(264, "SPD Up Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 9) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(265, "SPD Up Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(266, "SPD Up Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(267, "SPD Up Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(268, "Crit Up Shop Upgrade 1", "Shop", []),
	LocationData(269, "Crit Up Shop Upgrade 2", "Shop", []),
	LocationData(270, "Crit Up Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(271, "Crit Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & Has("Stamps Shop Upgrade"))),
	LocationData(272, "Crit Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 2)) & Has("Money Gain Up Progressive Shop Upgrade", 4) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(273, "Pick Up Range Shop Upgrade 1", "Shop", []),
	LocationData(274, "Pick Up Range Shop Upgrade 2", "Shop", []),
	LocationData(275, "Pick Up Range Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(276, "Pick Up Range Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(277, "Pick Up Range Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(278, "Pick Up Range Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 6) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(279, "Pick Up Range Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 9) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(280, "Pick Up Range Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(281, "Pick Up Range Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(282, "Pick Up Range Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(283, "Haste Shop Upgrade 1", "Shop", []),
	LocationData(284, "Haste Shop Upgrade 2", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(285, "Haste Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(286, "Haste Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(287, "Haste Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 6) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(288, "Regeneration Shop Upgrade 1", "Shop", []),
	LocationData(289, "Regeneration Shop Upgrade 2", "Shop", []),
	LocationData(290, "Regeneration Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(291, "Regeneration Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(292, "Regeneration Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(293, "Defense Up Shop Upgrade 1", "Shop", []),
	LocationData(294, "Defense Up Shop Upgrade 2", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(295, "Defense Up Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(296, "Defense Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(297, "Defense Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 7) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(298, "Special Cooldown Reduction Shop Upgrade 1", "Shop", []),
	LocationData(299, "Special Cooldown Reduction Shop Upgrade 2", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(300, "Special Cooldown Reduction Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(301, "Special Cooldown Reduction Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(302, "Special Cooldown Reduction Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 7) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(303, "Skill Up Shop Upgrade 1", "Shop", []),
	LocationData(304, "Skill Up Shop Upgrade 2", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(305, "Skill Up Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(306, "Skill Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(307, "Skill Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 4) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 7) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(308, "Skill Up Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(309, "Skill Up Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(310, "Skill Up Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(311, "Skill Up Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(312, "Skill Up Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(313, "EXP Gain Up Shop Upgrade 1", "Shop", []),
	LocationData(314, "EXP Gain Up Shop Upgrade 2", "Shop", []),
	LocationData(315, "EXP Gain Up Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(316, "EXP Gain Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & Has("Stamps Shop Upgrade"))),
	LocationData(317, "EXP Gain Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 2)) & Has("Money Gain Up Progressive Shop Upgrade", 4) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(318, "Food Drop Up Shop Upgrade 1", "Shop", []),
	LocationData(319, "Food Drop Up Shop Upgrade 2", "Shop", []),
	LocationData(320, "Food Drop Up Shop Upgrade 3", "Shop", []),
	LocationData(321, "Food Drop Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(322, "Food Drop Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 2)) & Has("Money Gain Up Progressive Shop Upgrade", 4) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(323, "Money Gain Up Shop Upgrade 1", "Shop", []),
	LocationData(324, "Money Gain Up Shop Upgrade 2", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(325, "Money Gain Up Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(326, "Money Gain Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(327, "Money Gain Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 6) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(328, "Money Gain Up Shop Upgrade 6", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(329, "Money Gain Up Shop Upgrade 7", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(330, "Money Gain Up Shop Upgrade 8", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(331, "Money Gain Up Shop Upgrade 9", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(332, "Money Gain Up Shop Upgrade 10", "Shop", [], (Has("Progressive Rod", 5) & Has("Progressive Axe", 8) & Has("Progressive Pickaxe", 8)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 4)) & Has("Money Gain Up Progressive Shop Upgrade", 10) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(333, "Enhancement Rate Up Shop Upgrade 1", "Shop", []),
	LocationData(334, "Enhancement Rate Up Shop Upgrade 2", "Shop", []),
	LocationData(335, "Enhancement Rate Up Shop Upgrade 3", "Shop", [], Has("Progressive Rod") | Has("Stamps Shop Upgrade")),
	LocationData(336, "Enhancement Rate Up Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & Has("Stamps Shop Upgrade"))),
	LocationData(337, "Enhancement Rate Up Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 2)) & Has("Money Gain Up Progressive Shop Upgrade", 4) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(338, "Marketing Shop Upgrade 1", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 1) & Has("Progressive Pickaxe", 1)) | (Has("Progressive Stage", 2) & Has("Money Gain Up Progressive Shop Upgrade", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(339, "Marketing Shop Upgrade 2", "Shop", [], (Has("Progressive Rod", 1) & Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)) | (Has("Progressive Stage", 3) & Has("Money Gain Up Progressive Shop Upgrade", 2) & Has("Stamps Shop Upgrade"))),
	LocationData(340, "Marketing Shop Upgrade 3", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)) | ((Has("Progressive Stage", 4) | Has("Progressive Stage (Hard)", 1)) & Has("Money Gain Up Progressive Shop Upgrade", 3) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(341, "Marketing Shop Upgrade 4", "Shop", [], (Has("Progressive Rod", 2) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 2)) & Has("Money Gain Up Progressive Shop Upgrade", 4) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(342, "Marketing Shop Upgrade 5", "Shop", [], (Has("Progressive Rod", 3) & Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)) | ((Has("Progressive Stage", 5) | Has("Progressive Stage (Hard)", 3)) & Has("Money Gain Up Progressive Shop Upgrade", 5) & item_level_requirement("Super Chatto Time!", 1) & Has("Stamps Shop Upgrade"))),
	LocationData(343, "Obtain 50 Wheat", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed")),
	LocationData(344, "Obtain 50 Tomato", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Tomato Seed")),
	LocationData(345, "Obtain 50 Potato", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Potato Seed")),
	LocationData(346, "Obtain 50 Rice", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Rice Seed")),
	LocationData(347, "Obtain 50 Onion", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Onion Seed")),
	LocationData(348, "Obtain 50 Carrot", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Carrot Seed")),
	LocationData(349, "Obtain 50 Green Bean", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Green Bean Seed")),
	LocationData(350, "Obtain 50 Pepper", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Pepper Seed")),
	LocationData(351, "Obtain 50 Strawberry", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Strawberry Seed")),
	LocationData(352, "Obtain 50 Corn", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Corn Seed")),
	LocationData(353, "Obtain 50 Radish", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Radish Seed")),
	LocationData(354, "Obtain 50 Garlic", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Garlic Seed")),
	LocationData(355, "Obtain 50 Shrimp", "HoloHouse", []),
	LocationData(356, "Obtain 50 Salmon", "HoloHouse", []),
	LocationData(357, "Obtain 50 Tuna", "HoloHouse", []),
	LocationData(358, "Obtain 50 Koi Fish", "HoloHouse", [], Has("Progressive Rod")),
	LocationData(359, "Obtain 50 Lobster", "HoloHouse", [], Has("Progressive Rod")),
	LocationData(360, "Obtain 50 Eel", "HoloHouse", [], Has("Progressive Rod")),
	LocationData(361, "Obtain 50 Pufferfish", "HoloHouse", [], Has("Progressive Rod", 2)),
	LocationData(362, "Obtain 50 Manta Ray", "HoloHouse", [], Has("Progressive Rod", 2)),
	LocationData(363, "Obtain 50 Turtle", "HoloHouse", [], Has("Progressive Rod", 3)),
	LocationData(364, "Obtain 50 Squid", "HoloHouse", [], Has("Progressive Rod", 3)),
	LocationData(365, "Obtain 50 Shark", "HoloHouse", [], Has("Progressive Rod", 4)),
	LocationData(366, "Obtain 50 Axolotl", "HoloHouse", [], Has("Progressive Rod", 4)),
	LocationData(367, "Cook 10 Tempura", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed")),
	LocationData(368, "Cook 10 Tuna Sandwich", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Tomato Seed")),
	LocationData(369, "Cook 10 Sushi Set", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Rice Seed")),
	LocationData(370, "Cook 10 Poke Bowl", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Rice Seed") & Has("Progressive Rod")),
	LocationData(371, "Cook 10 Lobster Dinner", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Potato Seed") & Has("Green Bean Seed") & Has("Progressive Rod")),
	LocationData(372, "Cook 10 Pufferfish Meal Set", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Radish Seed") & Has("Rice Seed") & Has("Onion Seed") & Has("Progressive Rod", 2)),
	LocationData(373, "Cook 10 Vegetarian Burger and Fries", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Potato Seed") & Has("Onion Seed")),
	LocationData(374, "Cook 10 Turtle Soup", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Pepper Seed") & Has("Potato Seed") & Has("Carrot Seed") & Has("Onion Seed") & Has("Progressive Rod", 3)),
	LocationData(375, "Cook 10 Unagi Don", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Rice Seed") & Has("Progressive Rod")),
	LocationData(376, "Cook 10 Calamari Set", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Radish Seed") & Has("Pepper Seed") & Has("Progressive Rod", 3)),
	LocationData(377, "Cook 10 Manta Ray Set", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Pepper Seed") & Has("Carrot Seed") & Has("Corn Seed") & Has("Progressive Rod", 2)),
	LocationData(378, "Cook 10 Fruit Sandwich", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Strawberry Seed")),
	LocationData(379, "Cook 10 Burger Meal", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Tomato Seed") & Has("Onion Seed")),
	LocationData(380, "Cook 10 Strange Seafood Soup", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Garlic Seed") & Has("Radish Seed") & Has("Corn Seed") & Has("Progressive Rod", 3)),
	LocationData(381, "Cook 10 Vegetable Soup", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Tomato Seed") & Has("Pepper Seed") & Has("Carrot Seed") & Has("Onion Seed") & Has("Corn Seed")),
	LocationData(382, "Cook 10 BBQ Squid", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Garlic Seed") & Has("Radish Seed") & Has("Onion Seed") & Has("Potato Seed") & Has("Progressive Rod", 3)),
	LocationData(383, "Cook 10 Spicy Seafood Udon", "HoloHouse", [], (Has("Standard Soil") | Has("Expedited Soil") | Has("Enhanced Soil")) & Has("Wheat Seed") & Has("Garlic Seed") & Has("Green Bean Seed") & Has("Progressive Rod", 3)),
	LocationData(384, "Make a Stone Axe", "HoloHouse", []),
	LocationData(385, "Make a Lead Axe", "HoloHouse", [], Has("Progressive Axe") & Has("Progressive Pickaxe")),
	LocationData(386, "Make an Iron Axe", "HoloHouse", [], Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)),
	LocationData(387, "Make a Myth Axe", "HoloHouse", [], Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)),
	LocationData(388, "Make a Promise Axe", "HoloHouse", [], Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)),
	LocationData(389, "Make an Advent Axe", "HoloHouse", [], Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)),
	LocationData(390, "Make a Justice Axe", "HoloHouse", [], Has("Progressive Axe", 6) & Has("Progressive Pickaxe", 6)),
	LocationData(391, "Make a Hololite Axe", "HoloHouse", [], Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)),
	LocationData(392, "Make a Stone Pickaxe", "HoloHouse", []),
	LocationData(393, "Make a Lead Pickaxe", "HoloHouse", [], Has("Progressive Axe") & Has("Progressive Pickaxe")),
	LocationData(394, "Make an Iron Pickaxe", "HoloHouse", [], Has("Progressive Axe", 2) & Has("Progressive Pickaxe", 2)),
	LocationData(395, "Make a Myth Pickaxe", "HoloHouse", [], Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)),
	LocationData(396, "Make a Promise Pickaxe", "HoloHouse", [], Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)),
	LocationData(397, "Make an Advent Pickaxe", "HoloHouse", [], Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)),
	LocationData(398, "Make a Justice Pickaxe", "HoloHouse", [], Has("Progressive Axe", 6) & Has("Progressive Pickaxe", 6)),
	LocationData(399, "Make a Hololite Pickaxe", "HoloHouse", [], Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)),
	LocationData(400, "Make a Basic Prism", "HoloHouse", [], Has("Progressive Axe") & Has("Progressive Pickaxe")),
	LocationData(401, "Make a Myth Prism", "HoloHouse", [], Has("Progressive Axe", 3) & Has("Progressive Pickaxe", 3)),
	LocationData(402, "Make a Promise Prism", "HoloHouse", [], Has("Progressive Axe", 4) & Has("Progressive Pickaxe", 4)),
	LocationData(403, "Make an Advent Prism", "HoloHouse", [], Has("Progressive Axe", 5) & Has("Progressive Pickaxe", 5)),
	LocationData(404, "Make a Justice Prism", "HoloHouse", [], Has("Progressive Axe", 6) & Has("Progressive Pickaxe", 6)),
	LocationData(405, "Make a Hololite Prism", "HoloHouse", [], Has("Progressive Axe", 7) & Has("Progressive Pickaxe", 7)),
	LocationData(406, "Reach Woodcutting Level 2", "HoloHouse", []),
	LocationData(407, "Reach Woodcutting Level 3", "HoloHouse", [], Has("Progressive Axe")),
	LocationData(408, "Reach Woodcutting Level 4", "HoloHouse", [], Has("Progressive Axe", 2)),
	LocationData(409, "Reach Woodcutting Level 5", "HoloHouse", [], Has("Progressive Axe", 3)),
	LocationData(410, "Reach Woodcutting Level 6", "HoloHouse", [], Has("Progressive Axe", 4)),
	LocationData(411, "Reach Woodcutting Level 7", "HoloHouse", [], Has("Progressive Axe", 5)),
	LocationData(412, "Reach Woodcutting Level 8", "HoloHouse", [], Has("Progressive Axe", 6)),
	LocationData(413, "Reach Woodcutting Level 9", "HoloHouse", [], Has("Progressive Axe", 7)),
	LocationData(414, "Reach Mining Level 2", "HoloHouse", []),
	LocationData(415, "Reach Mining Level 3", "HoloHouse", [], Has("Progressive Pickaxe")),
	LocationData(416, "Reach Mining Level 4", "HoloHouse", [], Has("Progressive Pickaxe", 2)),
	LocationData(417, "Reach Mining Level 5", "HoloHouse", [], Has("Progressive Pickaxe", 3)),
	LocationData(418, "Reach Mining Level 6", "HoloHouse", [], Has("Progressive Pickaxe", 4)),
	LocationData(419, "Reach Mining Level 7", "HoloHouse", [], Has("Progressive Pickaxe", 5)),
	LocationData(420, "Reach Mining Level 8", "HoloHouse", [], Has("Progressive Pickaxe", 6)),
	LocationData(421, "Reach Mining Level 9", "HoloHouse", [], Has("Progressive Pickaxe", 7)),
	LocationData(422, "Defeat 1 Chumbud", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(423, "Defeat 1 Chumbud (Q)", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(424, "Defeat 1 Deadbeat", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(425, "Defeat 1 Deadbeat (Q)", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(426, "Defeat 1 Takodachi", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(427, "Defeat 1 KFP", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(428, "Defeat 1 Tea-mate", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(429, "Defeat 1 Cursed Bubba", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(430, "Defeat 1 Smol Ame", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(431, "Defeat 1 Brat", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(432, "Defeat 1 Bae (Halloween)", "StageEnemyCheck", [], stage_rule_requirement(1, True)),
	LocationData(433, "Defeat 1 Hooman", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(434, "Defeat 1 Sapling", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(435, "Defeat 1 Kronie", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(436, "Defeat 1 Sanalite", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(437, "Defeat 1 Yatagarasu", "StageEnemyCheck", [], stage_rule_requirement(1, True)),
	LocationData(438, "Defeat 1 GuyRys", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(439, "Defeat 1 Irystocrat (Legacy)", "StageEnemyCheck", [], stage_rule_requirement(1, True)),
	LocationData(440, "Defeat 1 Bloom & Gloom", "StageEnemyCheck", [], stage_rule_requirement(1, True)),
	LocationData(441, "Defeat 1 Sukonbu", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(442, "Defeat 1 Fubu-chun", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(443, "Defeat 1 Oruyanke", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(2, True)),
	LocationData(444, "Defeat 1 Miteiru", "StageEnemyCheck", [], stage_rule_requirement(2, True)),
	LocationData(445, "Defeat 1 Fubura", "StageEnemyCheck", [], stage_rule_requirement(1, False) | stage_rule_requirement(1, True)),
	LocationData(446, "Defeat 1 Miofa", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(447, "Defeat 1 Koronesuki", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(448, "Defeat 1 Onigiriya", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(449, "Defeat 1 35P", "StageEnemyCheck", [], stage_rule_requirement(2, False)),
	LocationData(450, "Defeat 1 Kintoki", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(451, "Defeat 1 Mikodanye", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(452, "Defeat 1 Soratomo", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(453, "Defeat 1 Pioneer", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(454, "Defeat 1 Hoshiyomi", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(455, "Defeat 1 Robosa", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(456, "Defeat 1 SSRB", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(1, True)),
	LocationData(457, "Defeat 1 Staff", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(458, "Defeat 1 A-chan", "StageEnemyCheck", [], stage_rule_requirement(2, False) | stage_rule_requirement(2, True)),
	LocationData(459, "Defeat 1 Harusaki Nodoka", "StageEnemyCheck", [], stage_rule_requirement(2, True)),
	LocationData(460, "Defeat 1 Matsurisu", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(461, "Defeat 1 Haaton", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(462, "Defeat 1 Kapumin", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(463, "Defeat 1 Obake-Chan", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(464, "Defeat 1 Rosetai", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(465, "Defeat 1 Subatomo", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(466, "Defeat 1 Shubangelion", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(467, "Defeat 1 Chocomate", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(468, "Defeat 1 Chocolat", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(469, "Defeat 1 Aquacrew", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(470, "Defeat 1 Shiokko", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(471, "Defeat 1 Nakirigumi", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(472, "Defeat 1 Poyoyo", "StageEnemyCheck", [], stage_rule_requirement(3, False)),
	LocationData(473, "Defeat 1 Spiderchama", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(3, True)),
	LocationData(474, "Defeat 1 Halloween Myth", "StageEnemyCheck", [], stage_rule_requirement(3, True)),
	LocationData(475, "Defeat 1 Moonafic", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(476, "Defeat 1 Moonabito", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(477, "Defeat 1 Risuner", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(478, "Defeat 1 Riscot", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(479, "Defeat 1 Ioforia", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(480, "Defeat 1 Zomrade", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(481, "Defeat 1 Udin", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(482, "Defeat 1 Merakyat", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(483, "Defeat 1 Melfriend", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(484, "Defeat 1 Kobokerz", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(485, "Defeat 1 Cilus", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(486, "Defeat 1 Zecretary", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(487, "Defeat 1 Bazo", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(488, "Defeat 1 Pemaloe", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(489, "Defeat 1 Area 15", "StageEnemyCheck", [], stage_rule_requirement(4, False) | stage_rule_requirement(4, True)),
	LocationData(490, "Defeat 1 Nousagi", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(491, "Defeat 1 Houshou no Ichimin", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(492, "Defeat 1 Elfriend", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(493, "Defeat 1 Knight's Order of Shirogane", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(494, "Defeat 1 Tatsunoko", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(495, "Defeat 1 Heimin", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(496, "Defeat 1 Upao", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(497, "Defeat 1 Watamate", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(498, "Defeat 1 Tokoyami Kenzoku", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(499, "Defeat 1 LuKnight", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(500, "Defeat 1 Nanoraaa", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(501, "Defeat 1 Pekodam", "StageEnemyCheck", [], stage_rule_requirement(5, False)),
	LocationData(502, "Defeat 1 GoriEla", "StageEnemyCheck", [], stage_rule_requirement(4, True)),
	LocationData(503, "Defeat 1 Otaku", "StageEnemyCheck", [], stage_rule_requirement(3, False) | stage_rule_requirement(2, True)),
]

item_levels = [
["Wamy Water", 7, 504],
["Psycho Axe", 7, 511],
["X-Potato", 7, 518],
["Bounce Ball", 7, 525],
["Sausage", 7, 532],
["Glowstick", 7, 539],
["Spider Cooking", 7, 546],
["Plug Type Asacoco", 7, 553],
["BL Book", 7, 560],
["Elite Lava Bucket", 7, 567],
["Holo Bomb", 7, 574],
["Cutting Board", 7, 581],
["Fan Beam", 7, 588],
["Idol Song", 7, 595],
["CEO's Tears", 7, 602],
["EN's Curse", 7, 609],
["Owl Dagger", 7, 616],
["Energy Drink", 3, 623],
["Plushie", 3, 626],
["Limiter", 3, 629],
["Beetle", 3, 632],
["Kusogaki Shackles", 3, 635],
["Ninja Headband", 3, 638],
["Chicken's Feather", 3, 641],
["Raven Feather", 1, 644],
["Body Pillow", 5, 645],
["Full Meal", 1, 650],
["Piki Piki Piman", 3, 651],
["Nurse's Horn", 3, 654],
["Headphones", 5, 657],
["Uber Sheep", 5, 662],
["Knightly Milk", 3, 667],
["Sake", 3, 670],
["Face Mask", 1, 673],
["Credit Card", 5, 674],
["Gorilla's Paw", 3, 679],
["Super Chatto Time!", 5, 682],
["Halu", 5, 687],
["Injection Type Asacoco", 3, 692],
["Idol Costume", 5, 695],
["GWS Pill", 3, 700],
["Just Bandage", 3, 703],
["Breastplate", 3, 706],
["Study Glasses", 5, 709],
["Blacksmith's Gear", 3, 714],
["Hope Soda", 5, 717],
["Stolen Piggy Bank", 3, 722],
["Candy Kingdom Sweets", 3, 725],
["Researcher's Coat", 3, 728],
["Membership", 3, 731],
["Devil Hat", 3, 734],
["Focus Shades", 3, 737],
["Corporation Pin", 3, 740],
["Promise Tiara", 3, 743],
]

for cur_item in item_levels:
	for level in range(cur_item[1]):
		location_data.append(LocationData(cur_item[2] + level, "Get Level " + str(level + 1) + " " + cur_item[0], "Stage Item Level", [], item_level_requirement(cur_item[0], level + 1)))

# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class HoloCureLocation(Location):
	game = "HoloCure"


def create_all_locations(world: HoloCureWorld) -> None:
	create_regular_locations(world)
	create_events(world)

def add_locations(world: HoloCureWorld, current_region: Region, current_locations: Mapping[str, int | None]) -> None:
	current_region.add_locations(current_locations, HoloCureLocation)
	[current_region.add_event("Achievement " + str(location_id), "Achievement Count", CanReachLocation(location_name), HoloCureLocation, HoloCureItem) for location_name, location_id in current_locations.items() if location_id >= 1 and location_id <= 201]
	for location_name, location_id in current_locations.items():
		world.location_data_is_enabled[location_id] = True

def add_all_locations(world: HoloCureWorld, valid_locations: list[int]) -> None:
	from .rules import is_stage_enabled, is_holo_house_enabled, is_in_hololive_member_list
	menu = world.get_region("Menu")
	shop = world.get_region("Shop")

	# TODO: Should probably just put these all in a map
	menu_locations = {}
	stage_locations = {}
	stage_enemy_check_locations = {}
	holo_house_locations = {}
	grindy_stage_locations = {}
	grindy_holo_house_locations = {}
	shop_locations = {}
	stage1_locations = {}
	stage2_locations = {}
	stage3_locations = {}
	stage4_locations = {}
	stage5_locations = {}
	stage1_hard_locations = {}
	stage2_hard_locations = {}
	stage3_hard_locations = {}
	stage4_hard_locations = {}
	timemode_locations = {}
	stage_item_level_locations = {}

	for cur_count in valid_locations:
		cur_location_data = location_data[cur_count - 1]
		cur_location_name = cur_location_data.location_name
		if cur_location_data.region_name == "Menu":
			menu_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage":
			stage_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "StageEnemyCheck":
			stage_enemy_check_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "HoloHouse":
			holo_house_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Grindy Stage":
			grindy_stage_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Grindy HoloHouse":
			grindy_holo_house_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Shop":
			shop_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 1":
			stage1_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 2":
			stage2_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 3":
			stage3_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 4":
			stage4_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 5":
			stage5_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 1 (Hard)":
			stage1_hard_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 2 (Hard)":
			stage2_hard_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 3 (Hard)":
			stage3_hard_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage 4 (Hard)":
			stage4_hard_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Time Mode":
			timemode_locations[cur_location_name] = cur_location_data.location_id
		elif cur_location_data.region_name == "Stage Item Level":
			stage_item_level_locations[cur_location_name] = cur_location_data.location_id

	
	if is_stage_enabled(world):
		stage = world.get_region("Stage")
		stage1 = world.get_region("Stage 1")
		stage2 = world.get_region("Stage 2")
		stage3 = world.get_region("Stage 3")
		stage4 = world.get_region("Stage 4")
		stage5 = world.get_region("Stage 5")
		stage1_hard = world.get_region("Stage 1 (Hard)")
		stage2_hard = world.get_region("Stage 2 (Hard)")
		stage3_hard = world.get_region("Stage 3 (Hard)")
		stage4_hard = world.get_region("Stage 4 (Hard)")
		timemode = world.get_region("Time Mode")
		add_locations(world, stage, stage_locations)
		add_locations(world, stage1, stage1_locations)
		add_locations(world, stage2, stage2_locations)
		add_locations(world, stage3, stage3_locations)
		add_locations(world, stage4, stage4_locations)
		add_locations(world, stage5, stage5_locations)
		add_locations(world, stage1_hard, stage1_hard_locations)
		add_locations(world, stage2_hard, stage2_hard_locations)
		add_locations(world, stage3_hard, stage3_hard_locations)
		add_locations(world, stage4_hard, stage4_hard_locations)
		add_locations(world, timemode, timemode_locations)
		if world.options.grindy_checks:
			grindy_stage = world.get_region("Grindy Stage")
			add_locations(world, stage, grindy_stage_locations)
		if world.options.enable_unique_enemy_checks:
			stage_enemy_check = world.get_region("StageEnemyCheck")
			add_locations(world, stage_enemy_check, stage_enemy_check_locations)
		if world.options.enable_item_level_locations:
			add_locations(world, stage, stage_item_level_locations)

	add_locations(world, menu, menu_locations)
	if is_holo_house_enabled(world):
		holo_house = world.get_region("HoloHouse")
		add_locations(world, holo_house, holo_house_locations)
		if world.options.grindy_checks:
			grindy_holo_house = world.get_region("Grindy HoloHouse")
			add_locations(world, grindy_holo_house, grindy_holo_house_locations)
	add_locations(world, shop, shop_locations)

def create_regular_locations(world: HoloCureWorld) -> None:
	from .rules import is_stage_enabled, is_holo_house_enabled, is_in_hololive_member_list
	# Finally, we need to put the Locations ("checks") into their regions.
	# Once again, before we do anything, we can grab our regions we created by using world.get_region()

	for cur_location_data in location_data:
		if not is_in_hololive_member_list(world, cur_location_data.character_name_list):
			continue
		if not is_stage_enabled(world):
			if cur_location_data.region_name == "Stage":
				continue
			elif cur_location_data.region_name == "Stage 1":
				continue
			elif cur_location_data.region_name == "Stage 2":
				continue
			elif cur_location_data.region_name == "Stage 3":
				continue
			elif cur_location_data.region_name == "Stage 4":
				continue
			elif cur_location_data.region_name == "Stage 5":
				continue
			elif cur_location_data.region_name == "Stage 1 (Hard)":
				continue
			elif cur_location_data.region_name == "Stage 2 (Hard)":
				continue
			elif cur_location_data.region_name == "Stage 3 (Hard)":
				continue
			elif cur_location_data.region_name == "Stage 4 (Hard)":
				continue
			elif cur_location_data.region_name == "Time Mode":
				continue
#		if not world.options.enable_hard_stages:
#			if cur_location_data.region_name == "Stage 1 (Hard)":
#				continue
#			elif cur_location_data.region_name == "Stage 2 (Hard)":
#				continue
#			elif cur_location_data.region_name == "Stage 3 (Hard)":
#				continue
#			elif cur_location_data.region_name == "Stage 4 (Hard)":
#				continue
		if (not is_stage_enabled(world) or not world.options.grindy_checks) and cur_location_data.region_name == "Grindy Stage":
			continue
		if (not is_stage_enabled(world) or not world.options.enable_unique_enemy_checks) and cur_location_data.region_name == "StageEnemyCheck":
			continue
		if (not is_stage_enabled(world) or not world.options.enable_item_level_locations) and cur_location_data.region_name == "Stage Item Level":
			continue
		if not is_holo_house_enabled(world):
			if cur_location_data.region_name == "HoloHouse":
				continue
		if (not is_holo_house_enabled(world) or not world.options.grindy_checks) and cur_location_data.region_name == "Grindy HoloHouse":
			continue

		if cur_location_data.location_id >= 1 and cur_location_data.location_id <= 201:
			if not getattr(world.multiworld, "generation_is_fake", False):
				if cur_location_data.location_name not in world.options.achievement_exclude_list.value:
					world.achievement_locations.append(cur_location_data.location_id)
		else:
			world.valid_locations.append(cur_location_data.location_id)

	if not getattr(world.multiworld, "generation_is_fake", False):
		goal_locations = []
		if world.options.end_goal == EndGoal.option_stage_member:
			[goal_locations.append(cur_location) for cur_location in world.achievement_locations if "Clear a Stage with " in location_data[cur_location - 1].location_name]
			if len(goal_locations) < world.options.hololive_member_goal.value:
				raise OptionError('Not enough locations for Stage Member goal')
			if world.options.allow_stage_clear_randomization:
				goal_locations = world.random.sample(goal_locations, min(len(goal_locations), world.options.hololive_member_goal.value))
			[world.achievement_locations.remove(cur_location) for cur_location in goal_locations]
		elif world.options.end_goal == EndGoal.option_stage:
			[goal_locations.append(cur_location.location_id) for cur_location in location_data if "Defeat the Boss of Stage" in cur_location.location_name and not "(Hard)" in cur_location.location_name]
			[world.achievement_locations.remove(cur_location) for cur_location in goal_locations if cur_location in world.achievement_locations]
		elif world.options.end_goal == EndGoal.option_stage_hard:
			[goal_locations.append(cur_location.location_id) for cur_location in location_data if "Defeat the Boss of Stage" in cur_location.location_name and "(Hard)" in cur_location.location_name]
			[world.achievement_locations.remove(cur_location) for cur_location in goal_locations if cur_location in world.achievement_locations]

		world.achievement_locations = world.random.sample(world.achievement_locations, max(0, min(len(world.achievement_locations), world.options.achievement_count - len(goal_locations))))
		world.achievement_locations += goal_locations
		if world.options.end_goal == EndGoal.option_achievement and len(world.achievement_locations) < world.options.achievement_goal:
			logger = logging.getLogger()
			logger.warning("There are fewer valid achievements than the goal which causes an impossible apworld. Lowering goal")
			world.options.achievement_goal.value = len(world.achievement_locations)

	world.valid_locations += world.achievement_locations
	
	add_all_locations(world, world.valid_locations)


def create_events(world: HoloCureWorld) -> None:
	from .rules import is_stage_enabled, is_in_hololive_member_list
	if is_stage_enabled(world):
		stage = world.get_region("Stage")
		for cur_location_id in world.valid_locations:
			if cur_location_id >= 1 and cur_location_id <= 201 and "Clear a Stage with " in location_data[cur_location_id - 1].location_name:
				stage.add_event(location_data[cur_location_id - 1].character_name_list[0] + " Stage", "Clear Stage Count", CanReachLocation(location_data[cur_location_id - 1].location_name), HoloCureLocation, HoloCureItem)

	# Sometimes, the player may perform in-game actions that allow them to progress which are not related to Items.
	# In our case, the player must press a button in the top left room to open the final boss door.
	# AP has something for this purpose: "Event locations" and "Event items".
	# An event location is no different than a regular location, except it has the address "None".
	# It is treated during generation like any other location, but then it is discarded.
	# This location cannot be "sent" and its item cannot be "received", but the item can be used in logic rules.
	# Since we are creating more locations and adding them to regions, we need to grab those regions again first.
	#      top_left_room = world.get_region("Top Left Room")
	#    final_boss_room = world.get_region("Final Boss Room")

	# One way to create an event is simply to use one of the normal methods of creating a location.
#    button_in_top_left_room = APQuestLocation(world.player, "Top Left Room Button", None, top_left_room)
#    top_left_room.locations.append(button_in_top_left_room)

	# We then need to put an event item onto the location.
	# An event item is an item whose code is "None" (same as the event location's address),
	# and whose classification is "progression". Item creation will be discussed more in items.py.
	# Note: Usually, items are created in world.create_items(), which for us happens in items.py.
	# However, when the location of an item is known ahead of time (as is the case with an event location/item pair),
	# it is common practice to create the item when creating the location.
	# Since locations also have to be finalized after world.create_regions(), which runs before world.create_items(),
	# we'll create both the event location and the event item in our locations.py code.
#    button_item = items.APQuestItem("Top Left Room Button Pressed", ItemClassification.progression, None, world.player)
#    button_in_top_left_room.place_locked_item(button_item)

	# A way simpler way to do create an event location/item pair is by using the region.create_event helper.
	# Luckily, we have another event we want to create: The Victory event.
	# We will use this event to track whether the player can win the game.
	# The Victory event is a completely optional abstraction - This will be discussed more in set_rules().
#    final_boss_room.add_event(
#        "Final Boss Defeated", "Victory", location_type=APQuestLocation, item_type=items.APQuestItem
#    )

	# If you create all your regions and locations line-by-line like this,
	# the length of your create_regions might get out of hand.
	# Many worlds use more data-driven approaches using dataclasses or NamedTuples.
	# However, it is worth understanding how the actual creation of regions and locations works,
	# That way, we're not just mindlessly copy-pasting! :)
