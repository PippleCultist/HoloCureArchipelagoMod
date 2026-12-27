#include <Aurie/shared.hpp>
#include <YYToolkit/YYTK_Shared.hpp>
#include "ScriptFunctions.h"
#include "CommonFunctions.h"
#include "CodeEvents.h"
#include "ModuleMain.h"
#include "APCpp/Archipelago.h"
#include "ArchipelagoMenu.h"
#include "Constants.h"
#include <unordered_set>
#include <stack>

extern CallbackManagerInterface* callbackManagerInterfacePtr;

extern std::unordered_map<std::string, itemIndexEnum> shopIDToIndexMap;
extern int serverSaveID;
extern std::string apPlayerName;
extern std::unordered_map<std::string, locationIndexEnum> itemNameToLocationMap;
extern std::unordered_map<std::string, locationIndexEnum> enemyIDToLocationMap;
extern std::map<itemIndexEnum, int> curObtainedItems;
extern std::unordered_map<std::string, itemIndexEnum> IDToProgressiveWeaponMap;
extern std::unordered_map<std::string, itemIndexEnum> IDToProgressiveItemMap;
extern bool isItemLevelCapsEnabled;
extern bool enableDebugLogs;

std::string curSaveName;
std::unordered_set<locationIndexEnum> obtainedLocationSet;

int curFrameNum = 0;
bool isInInitialPlayerSaveLoad = false;

RValue& CanSubmitScoreFuncBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	ReturnValue.m_Kind = VALUE_BOOL;
	ReturnValue.m_Real = 0;
	callbackManagerInterfacePtr->CancelOriginalFunction();
	return ReturnValue;
}

RValue& DoAchievementBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "DoAchievementBefore");
	}
	RValue achievementsMap = g_ModuleInterface->CallBuiltin("variable_global_get", { "achievementsMap" });
	if (achievementsMap.m_Kind != VALUE_UNDEFINED)
	{
		RValue curAchievement = g_ModuleInterface->CallBuiltin("ds_map_find_value", { achievementsMap, *Args[0] });
		if (curAchievement.m_Kind == VALUE_UNDEFINED)
		{
			callbackManagerInterfacePtr->LogToFile(MODNAME, "ERROR: achievement %s is named incorrectly. Attempting to fix", Args[0]->ToCString());
			if (Args[0]->ToString().compare("payday") == 0)
			{
				curAchievement = g_ModuleInterface->CallBuiltin("ds_map_find_value", { achievementsMap, "payDay" });
			}
			else
			{
				callbackManagerInterfacePtr->LogToFile(MODNAME, "ERROR: couldn't fix achievement name");
				return ReturnValue;
			}
		}
		locationIndexEnum locationNumber = static_cast<locationIndexEnum>(getInstanceVariable(curAchievement, GML_achievementNumber).ToInt32() + 1);

		sendAPCheck(Self, locationNumber);
	}
	return ReturnValue;
}

RValue& UnlockThingBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	callbackManagerInterfacePtr->CancelOriginalFunction();
	return ReturnValue;
}

RValue& newDSMapSecureLoadBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "newDSMapSecureLoadBefore");
	}
	if (Args[0]->ToString().compare("save_n.dat") == 0)
	{
		RValue** args = new RValue * [1];
		RValue saveName = curSaveName.c_str();
		args[0] = &saveName;
		callbackManagerInterfacePtr->CancelOriginalFunction();
		return origNewDSMapMapSecureLoadScript(Self, Other, ReturnValue, numArgs, args);
	}

	return ReturnValue;
}

RValue& newDSMapSecureSaveBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "newDSMapSecureSaveBefore");
	}
	if (Args[1]->ToString().compare("save_n.dat") == 0)
	{
		if (curSaveName.empty())
		{
			callbackManagerInterfacePtr->CancelOriginalFunction();
			return ReturnValue;
		}
		RValue** args = new RValue*[2];
		RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
		RValue saveName = curSaveName.c_str();
		args[0] = &playerSave;
		args[1] = &saveName;
		callbackManagerInterfacePtr->CancelOriginalFunction();
		return origNewDSMapMapSecureSaveScript(Self, Other, ReturnValue, numArgs, args);
	}
	
	return ReturnValue;
}

RValue& InitialPlayerSaveLoadBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	isInInitialPlayerSaveLoad = true;
	return ReturnValue;
}

RValue& InitialPlayerSaveLoadAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	isInInitialPlayerSaveLoad = false;
	return ReturnValue;
}

RValue& CheckPlayerSaveBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	RValue defaultPlayerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "defaultPlayerSave" });
	RValue emptyWeaponArr = g_ModuleInterface->CallBuiltin("array_create", { 0 });
	g_ModuleInterface->CallBuiltin("ds_map_set", { defaultPlayerSave, "unlockedWeapons", emptyWeaponArr });
	RValue emptyItemArr = g_ModuleInterface->CallBuiltin("array_create", { 0 });
	g_ModuleInterface->CallBuiltin("ds_map_set", { defaultPlayerSave, "unlockedItems", emptyItemArr });
	RValue emptyStageArr = g_ModuleInterface->CallBuiltin("array_create", { 0 });
	g_ModuleInterface->CallBuiltin("ds_map_set", { defaultPlayerSave, "unlockedStages", emptyStageArr });
	return ReturnValue;
}

RValue& SetFirstCharacterDataBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	callbackManagerInterfacePtr->CancelOriginalFunction();
	return ReturnValue;
}

RValue& CheckPastAchievementsBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	callbackManagerInterfacePtr->CancelOriginalFunction();
	return ReturnValue;
}

RValue& TotalRefundShopCreateBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	callbackManagerInterfacePtr->CancelOriginalFunction();
	return ReturnValue;
}

RValue& RefundPlayerStatUpShopCreateBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (numArgs < 2 || Args[1]->ToInt32() != 0)
	{
		callbackManagerInterfacePtr->CancelOriginalFunction();
	}
	return ReturnValue;
}

RValue& LevelPlayerStatUpShopCreateBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "LevelPlayerStatUpShopCreateBefore");
	}
	std::string removePrefixStr = Args[0]->ToString().substr(3);
	auto find = shopIDToIndexMap.find(removePrefixStr);
	if (find != shopIDToIndexMap.end())
	{
		RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
		int saveLevel = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, *Args[0] }).ToInt32();
		sendAPCheck(Self, static_cast<locationIndexEnum>(shopItemToLocationMap[find->second] + saveLevel));
	}
	
	return ReturnValue;
}

RValue& ConfirmedShopCreateAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	int shopMode = getInstanceVariable(Self, GML_shopMode).ToInt32();
	if (shopMode == 0)
	{
		setInstanceVariable(Self, GML_shopMode, -1);
	}
	return ReturnValue;
}

RValue& InitRodsBloopCreateAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	RValue rodArray = getInstanceVariable(Self, GML_rodArray);
	int arrLen = g_ModuleInterface->CallBuiltin("array_length", { rodArray }).ToInt32();
	for (int i = 0; i < arrLen; i++)
	{
		setInstanceVariable(rodArray[i], GML_inventoryValue, 100000000);
	}
	return ReturnValue;
}

RValue& InitSoilAndSeedsNemuCreateAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "InitSoilAndSeedsNemuCreateAfter");
	}
	RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
	RValue AP_unlockedFarm = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "AP_unlockedFarm" });
	RValue itemArray = getInstanceVariable(Self, GML_itemArray);
	int arrLen = g_ModuleInterface->CallBuiltin("array_length", { itemArray }).ToInt32();
	for (int i = 0; i < arrLen; i++)
	{
		if (AP_unlockedFarm.m_Kind == VALUE_UNDEFINED || !g_ModuleInterface->CallBuiltin("struct_exists", { AP_unlockedFarm, getInstanceVariable(itemArray[i], GML_inventoryID) }).ToBoolean())
		{
			setInstanceVariable(itemArray[i], GML_inventoryValue, 100000000);
		}
	}
	return ReturnValue;
}

RValue& InventoryAddAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "InventoryAddAfter");
	}
	RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
	RValue inventory = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "inventory" });
	int inventoryLen = g_ModuleInterface->CallBuiltin("array_length", { inventory }).ToInt32();
	RValue updatedItem;
	int foundIndex = -1;

	for (int i = 0; i < inventoryLen; i++)
	{
		if (Args[0]->ToString().compare(inventory[i][0].ToString()) == 0)
		{
			foundIndex = i;
			updatedItem = inventory[i];
			break;
		}
	}

	if (foundIndex == -1)
	{
		loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't find item {}", Args[0]->ToString()));
		return ReturnValue;
	}

	int updatedItemMaxCount = updatedItem[2].ToInt32();

	if (updatedItemMaxCount >= 50)
	{
		sendAPCheck(Self, itemNameToLocationMap[updatedItem[0].ToString()]);
	}

	return ReturnValue;
}

RValue& ConfirmCookingPotCreateBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "ConfirmCookingPotCreateBefore");
	}
	RValue interacting = getInstanceVariable(Self, GML_interacting);
	RValue canControl = getInstanceVariable(Self, GML_canControl);
	if (interacting.ToBoolean() && canControl.ToBoolean())
	{
		RValue pauseMenu = getInstanceVariable(Self, GML_pauseMenu);
		if (pauseMenu.ToInt32() == 3)
		{
			RValue cookConfirm = getInstanceVariable(Self, GML_cookConfirm);
			if (cookConfirm.ToBoolean())
			{
				RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
				RValue displayingInventory = getInstanceVariable(Self, GML_displayingInventory);
				RValue inventorySelect = getInstanceVariable(Self, GML_inventorySelect);
				RValue optionID = getInstanceVariable(displayingInventory[inventorySelect.ToInt32()], GML_optionID);
				std::string cookingName = std::format("AP_Cook{}", optionID.ToString());
				RValue saveData = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, cookingName.c_str() });
				int newCount = saveData.m_Kind == VALUE_UNDEFINED ? 1 : saveData.ToInt32() + 1;
				g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, cookingName.c_str(), newCount });
				if (newCount >= 10)
				{
					sendAPCheck(Self, itemNameToLocationMap[optionID.ToString()]);
				}
			}
		}
	}
	
	return ReturnValue;
}

RValue& ConfirmCkiaCreateAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "ConfirmCkiaCreateAfter");
	}
	RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
	g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "usingAxe", curObtainedItems[itemIndexEnum_ProgressiveAxe] });
	g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "usingPick", curObtainedItems[itemIndexEnum_ProgressivePickaxe] });
	RValue axeUnlock = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "axeUnlock" });
	RValue pickUnlock = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "pickUnlock" });
	RValue armorUnlock = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "armorUnlock" });
	int axeUnlockLen = g_ModuleInterface->CallBuiltin("array_length", { axeUnlock }).ToInt32();
	int pickUnlockLen = g_ModuleInterface->CallBuiltin("array_length", { pickUnlock }).ToInt32();
	int armorUnlockLen = g_ModuleInterface->CallBuiltin("array_length", { armorUnlock }).ToInt32();
	for (int i = 1; i < axeUnlockLen; i++)
	{
		if (axeUnlock[i].ToBoolean())
		{
			locationIndexEnum locationIndex = static_cast<locationIndexEnum>(locationIndexEnum_MakeStoneAxe + i - 1);
			if (locationIndex > locationIndexEnum_MakeHololiteAxe)
			{
				loggingCallback(LOG_SEVERITY_ERROR, std::format("Invalid Axe Check {}", static_cast<int>(locationIndex)));
			}
			else
			{
				sendAPCheck(Self, locationIndex);
			}
		}
	}
	for (int i = 1; i < pickUnlockLen; i++)
	{
		if (pickUnlock[i].ToBoolean())
		{
			locationIndexEnum locationIndex = static_cast<locationIndexEnum>(locationIndexEnum_MakeStonePickaxe + i - 1);
			if (locationIndex > locationIndexEnum_MakeHololitePickaxe)
			{
				loggingCallback(LOG_SEVERITY_ERROR, std::format("Invalid Pickaxe Check {}", static_cast<int>(locationIndex)));
			}
			else
			{
				sendAPCheck(Self, locationIndex);
			}
		}
	}
	for (int i = 0; i < armorUnlockLen; i++)
	{
		if (armorUnlock[i].ToBoolean())
		{
			locationIndexEnum locationIndex = static_cast<locationIndexEnum>(locationIndexEnum_MakeBasicPrism + i);
			if (locationIndex > locationIndexEnum_MakeHololitePrism)
			{
				loggingCallback(LOG_SEVERITY_ERROR, std::format("Invalid Prism Check {}", static_cast<int>(locationIndex)));
			}
			else
			{
				sendAPCheck(Self, locationIndex);
			}
		}
	}
	return ReturnValue;
}

RValue& CheckLevelingForgeGatherCreateAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "CheckLevelingForgeGatherCreateAfter");
	}
	RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
	int woodLevel = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "woodLevel" }).ToInt32();
	int mineLevel = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "mineLevel" }).ToInt32();
	for (int i = 1; i < woodLevel; i++)
	{
		locationIndexEnum locationIndex = static_cast<locationIndexEnum>(locationIndexEnum_ReachWoodcuttingLevel2 + i - 1);
		if (locationIndex > locationIndexEnum_ReachWoodcuttingLevel9)
		{
			loggingCallback(LOG_SEVERITY_ERROR, std::format("Invalid Woodcutting Level Check {}", static_cast<int>(locationIndex)));
		}
		else
		{
			sendAPCheck(Self, locationIndex);
		}
	}
	for (int i = 1; i < mineLevel; i++)
	{
		locationIndexEnum locationIndex = static_cast<locationIndexEnum>(locationIndexEnum_ReachMiningLevel2 + i - 1);
		if (locationIndex > locationIndexEnum_ReachMiningLevel9)
		{
			loggingCallback(LOG_SEVERITY_ERROR, std::format("Invalid Mining Level Check {}", static_cast<int>(locationIndex)));
		}
		else
		{
			sendAPCheck(Self, locationIndex);
		}
	}
	return ReturnValue;
}

RValue& DieEnemyCreateBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "DieEnemyCreateBefore");
	}
	std::string fanLetterID = getInstanceVariable(Self, GML_fanLetterID).ToString();
	
	if (fanLetterID.empty())
	{
		return ReturnValue;
	}

	auto find = enemyIDToLocationMap.find(fanLetterID);

	if (find == enemyIDToLocationMap.end())
	{
		if (fanLetterID.compare("Fubuchun") == 0)
		{
			return ReturnValue;
		}
		loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't find enemy id for {}", fanLetterID));
		return ReturnValue;
	}

	sendAPCheck(Self, find->second);

	return ReturnValue;
}

std::unordered_map<std::string, int> origItemMaxLevel;

RValue& GeneratePossibleOptionsPlayerManagerOther23Before(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (isItemLevelCapsEnabled)
	{
		RValue itemsMap = getInstanceVariable(Self, GML_ITEMS);
		RValue weapons = getInstanceVariable(Self, GML_weapons);
		RValue playerCharacter = getInstanceVariable(Self, GML_playerCharacter);
		if (!g_ModuleInterface->CallBuiltin("instance_exists", { playerCharacter }).ToBoolean())
		{
			playerCharacter = getInstanceVariable(Self, GML_playerSnapshot);
		}
		RValue unlockedItems = getInstanceVariable(Self, GML_unlockedItems);
		int arrLen = g_ModuleInterface->CallBuiltin("array_length", { unlockedItems }).ToInt32();

		origItemMaxLevel.clear();
		for (int i = 0; i < arrLen; i++)
		{
			RValue curUnlockedItemKey = unlockedItems[i];
			RValue curUnlockedItem = g_ModuleInterface->CallBuiltin("ds_map_find_value", { itemsMap, curUnlockedItemKey });
			origItemMaxLevel[curUnlockedItemKey.ToString()] = getInstanceVariable(curUnlockedItem, GML_maxLevel).ToInt32();
			setInstanceVariable(curUnlockedItem, GML_maxLevel, curObtainedItems[IDToProgressiveItemMap[curUnlockedItemKey.ToString()]]);
		}

		RValue weaponNames = g_ModuleInterface->CallBuiltin("variable_struct_get_names", { weapons });
		arrLen = g_ModuleInterface->CallBuiltin("array_length", { weaponNames }).ToInt32();
		for (int i = 0; i < arrLen; i++)
		{
			RValue curWeaponName = weaponNames[i];
			RValue curWeapon = g_ModuleInterface->CallBuiltin("variable_struct_get", { weapons, curWeaponName });
			if (!IDToProgressiveWeaponMap.contains(curWeaponName.ToString()))
			{
				RValue charSelected = g_ModuleInterface->CallBuiltin("variable_global_get", { "charSelected" });
				RValue attackID = getInstanceVariable(charSelected, GML_attackID);
				if (curWeaponName.ToString().compare(attackID.ToCString()) != 0)
				{
					loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't find weapon: {}", curWeaponName.ToString()));
				}
				continue;
			}
			setInstanceVariable(curWeapon, GML_maxLevel, curObtainedItems[IDToProgressiveWeaponMap[curWeaponName.ToString()]]);
		}

		RValue attacks = getInstanceVariable(playerCharacter, GML_attacks);
		RValue attackNames = g_ModuleInterface->CallBuiltin("ds_map_keys_to_array", { attacks });
		int attacksNamesLength = g_ModuleInterface->CallBuiltin("ds_map_size", { attacks }).ToInt32();
		for (int i = 0; i < attacksNamesLength; i++)
		{
			RValue curAttackName = attackNames[i];
			RValue curWeapon = g_ModuleInterface->CallBuiltin("ds_map_find_value", { attacks, curAttackName });
			RValue config = getInstanceVariable(curWeapon, GML_config);
			RValue optionType = getInstanceVariable(config, GML_optionType);
			if (optionType.ToString().compare("Weapon") == 0)
			{
				if (!IDToProgressiveWeaponMap.contains(curAttackName.ToString()))
				{
					RValue charSelected = g_ModuleInterface->CallBuiltin("variable_global_get", { "charSelected" });
					RValue attackID = getInstanceVariable(charSelected, GML_attackID);
					if (curAttackName.ToString().compare(attackID.ToCString()) != 0)
					{
						loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't find weapon: {}", curAttackName.ToString()));
					}
					continue;
				}
				setInstanceVariable(config, GML_maxLevel, curObtainedItems[IDToProgressiveWeaponMap[curAttackName.ToString()]]);
			}
		}
	}
	return ReturnValue;
}

RValue& GeneratePossibleOptionsPlayerManagerOther23After(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (isItemLevelCapsEnabled)
	{
		RValue itemsMap = getInstanceVariable(Self, GML_ITEMS);
		RValue weapons = getInstanceVariable(Self, GML_weapons);
		RValue playerCharacter = getInstanceVariable(Self, GML_playerCharacter);
		if (!g_ModuleInterface->CallBuiltin("instance_exists", { playerCharacter }).ToBoolean())
		{
			playerCharacter = getInstanceVariable(Self, GML_playerSnapshot);
		}
		RValue unlockedItems = getInstanceVariable(Self, GML_unlockedItems);
		int arrLen = g_ModuleInterface->CallBuiltin("array_length", { unlockedItems }).ToInt32();

		for (int i = 0; i < arrLen; i++)
		{
			RValue curUnlockedItemKey = unlockedItems[i];
			RValue curUnlockedItem = g_ModuleInterface->CallBuiltin("ds_map_find_value", { itemsMap, curUnlockedItemKey });
			setInstanceVariable(curUnlockedItem, GML_maxLevel, origItemMaxLevel[curUnlockedItemKey.ToString()]);
		}

		RValue weaponNames = g_ModuleInterface->CallBuiltin("variable_struct_get_names", { weapons });
		arrLen = g_ModuleInterface->CallBuiltin("array_length", { weaponNames }).ToInt32();
		for (int i = 0; i < arrLen; i++)
		{
			RValue curWeaponName = weaponNames[i];
			RValue curWeapon = g_ModuleInterface->CallBuiltin("variable_struct_get", { weapons, curWeaponName });
			// Assume weapon max level is going to remain 7 for now
			setInstanceVariable(curWeapon, GML_maxLevel, 7);
		}

		RValue attacks = getInstanceVariable(playerCharacter, GML_attacks);
		RValue attackNames = g_ModuleInterface->CallBuiltin("ds_map_keys_to_array", { attacks });
		int attacksNamesLength = g_ModuleInterface->CallBuiltin("ds_map_size", { attacks }).ToInt32();
		for (int i = 0; i < attacksNamesLength; i++)
		{
			RValue curAttackName = attackNames[i];
			RValue curWeapon = g_ModuleInterface->CallBuiltin("ds_map_find_value", { attacks, curAttackName });
			RValue config = getInstanceVariable(curWeapon, GML_config);
			RValue optionType = getInstanceVariable(config, GML_optionType);
			if (optionType.ToString().compare("Weapon") == 0)
			{
				// Assume weapon max level is going to remain 7 for now
				setInstanceVariable(config, GML_maxLevel, 7);
			}
		}
	}
	return ReturnValue;
}

RValue& AddAttackPlayerManagerOther24After(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	RValue weapons = getInstanceVariable(Self, GML_weapons);
	RValue curWeapon = g_ModuleInterface->CallBuiltin("variable_struct_get", { weapons, *Args[0] });
	RValue level = getInstanceVariable(curWeapon, GML_level);

	auto find = itemNameToLocationMap.find(Args[0]->ToString());
	if (find != itemNameToLocationMap.end())
	{
		// Weapons are 1-indexed while items are 0-indexed
		sendAPCheck(Self, static_cast<locationIndexEnum>(find->second + level.ToInt32() - 1));
	}
	return ReturnValue;
}

RValue& AddItemPlayerManagerOther24After(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	RValue itemsMap = getInstanceVariable(Self, GML_ITEMS);
	RValue curItem = g_ModuleInterface->CallBuiltin("ds_map_find_value", { itemsMap, *Args[0] });
	RValue level = getInstanceVariable(curItem, GML_level);
	RValue maxLevel = getInstanceVariable(curItem, GML_maxLevel);

	// Prevent super items from causing issues
	if (level.ToInt32() < maxLevel.ToInt32())
	{
		auto find = itemNameToLocationMap.find(Args[0]->ToString());
		if (find != itemNameToLocationMap.end())
		{
			sendAPCheck(Self, static_cast<locationIndexEnum>(find->second + level.ToInt32()));
		}
	}
	
	return ReturnValue;
}

RValue& PopAchievementAchievementsCreateBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	callbackManagerInterfacePtr->CancelOriginalFunction();
	return ReturnValue;
}

bool isInDrawPopUp = false;

RValue& DrawPopUpAchievementsCreateBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	isInDrawPopUp = true;
	return ReturnValue;
}

RValue& DrawPopUpAchievementsCreateAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	isInDrawPopUp = false;
	return ReturnValue;
}

RValue& DrawTextScribbleExtBefore(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	if (isInDrawPopUp)
	{
		callbackManagerInterfacePtr->CancelOriginalFunction();
		RValue achievementPopUps = getInstanceVariable(Self, GML_achievementPopUps);
		std::string locationName = getInstanceVariable(achievementPopUps[0], GML_locationName).ToString();
		std::string playerName = getInstanceVariable(achievementPopUps[0], GML_playerName).ToString();
		bool isSending = getInstanceVariable(achievementPopUps[0], GML_isSending).ToBoolean();
		RValue message = std::format("{}\n{}{}", locationName.length() > 10 ? locationName.substr(0, 10) + "..." : locationName, isSending ? "<" : ">", playerName).c_str();
		callbackManagerInterfacePtr->CancelOriginalFunction();
		RValue** args = new RValue*[9];
		args[0] = Args[0];
		args[1] = Args[1];
		args[2] = &message;
		args[3] = Args[3];
		args[4] = Args[4];
		args[5] = Args[5];
		args[6] = Args[6];
		args[7] = Args[7];
		args[8] = Args[8];
		return origDrawTextScribbleExtScript(Self, Other, ReturnValue, numArgs, args);
	}
	return ReturnValue;
}

std::stack<int> prevWeaponLimitStack;
std::stack<int> prevItemLimitStack;

RValue& OptionPlayerManagerOther23Before(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	int prevWeaponLimit = getInstanceVariable(Self, GML_weaponLimit).ToInt32();
	int prevItemLimit = getInstanceVariable(Self, GML_itemLimit).ToInt32();

	prevWeaponLimitStack.push(prevWeaponLimit);
	prevItemLimitStack.push(prevItemLimit);

	if (g_ModuleInterface->CallBuiltin("array_length", { getInstanceVariable(Self, GML_newWeaponsContainer) }).ToInt32() == 0)
	{
		int numberOfOwnedWeapons = getInstanceVariable(Self, GML_numberOfOwnedWeapons).ToInt32();
		if (numberOfOwnedWeapons < prevWeaponLimit)
		{
			setInstanceVariable(Self, GML_weaponLimit, numberOfOwnedWeapons);
		}
	}
	if (g_ModuleInterface->CallBuiltin("array_length", { getInstanceVariable(Self, GML_newItemsContainer) }).ToInt32() == 0)
	{
		int numberOfOwnedItems = getInstanceVariable(Self, GML_numberOfOwnedItems).ToInt32();
		if (numberOfOwnedItems < prevItemLimit)
		{
			setInstanceVariable(Self, GML_itemLimit, numberOfOwnedItems);
		}
	}
	return ReturnValue;
}

RValue& OptionPlayerManagerOther23After(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
	int prevWeaponLimit = prevWeaponLimitStack.top();
	int prevItemLimit = prevItemLimitStack.top();
	prevWeaponLimitStack.pop();
	prevItemLimitStack.pop();
	setInstanceVariable(Self, GML_weaponLimit, prevWeaponLimit);
	setInstanceVariable(Self, GML_itemLimit, prevItemLimit);
	return ReturnValue;
}

RValue& InitializeCharacterPlayerManagerCreateAfter(CInstance* Self, CInstance* Other, RValue& ReturnValue, int numArgs, RValue** Args)
{
//	RValue playerCharacter = getInstanceVariable(Self, GML_playerCharacter);
//	setInstanceVariable(playerCharacter, GML_haatoMode, 0);
	return ReturnValue;
}