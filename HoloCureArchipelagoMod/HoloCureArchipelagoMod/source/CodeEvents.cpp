#define _CRT_SECURE_NO_WARNINGS
#define STB_IMAGE_IMPLEMENTATION
#include "CommonFunctions.h"
#include "CodeEvents.h"
#include "ScriptFunctions.h"
#include "ArchipelagoMenu.h"
#include <random>
#include <queue>
#include <numbers>
#include <unordered_set>

#include "APCpp/Archipelago.h"
#include "Constants.h"

extern CallbackManagerInterface* callbackManagerInterfacePtr;
extern std::map<itemIndexEnum, int> curObtainedItems;
extern std::deque<itemIndexEnum> itemIndexReceiveQueue;
extern std::unordered_set<locationIndexEnum> obtainedLocationSet;
extern std::map<locationIndexEnum, std::string> locationToNameMap;
extern std::unordered_set<locationIndexEnum> grindyLocations;
extern std::unordered_set<locationIndexEnum> stageLocations;
extern std::unordered_map<goalIndexEnum, std::unordered_set<locationIndexEnum>> goalIndexToLocationListMap;
extern std::unordered_set<locationIndexEnum> holoHouseRandomizationLocations;
extern std::unordered_map<itemIndexEnum, std::string> holoHouseItemToIDMap;
extern std::unordered_set<locationIndexEnum> enemyCheckLocations;
extern std::unordered_set<std::string> hololiveMemberIncludeList;
extern std::map<locationIndexEnum, std::vector<std::string>> locationToCharacterNameMap;
extern std::unordered_set<int> achievementLocationSet;
extern std::unordered_map<std::string, itemIndexEnum> IDToProgressiveWeaponMap;
extern std::unordered_map<std::string, itemIndexEnum> IDToProgressiveItemMap;
extern std::deque<popUpAPData> popUpAPDataDeque;
extern std::unordered_map<std::string, std::string> itemNameToAssetIndexNameMap;
extern std::unordered_map<std::string, int> assetIndexNameToIndexMap;
extern std::vector<charRandoData> skillMainWeaponSpecialMapping;

extern std::string apPlayerName;
extern bool newConnectSendChecks;
extern bool isGrindyChecksEnabled;
extern bool isStageEnabled;
extern bool isHoloHouseRandomizationEnabled;
extern bool isUniqueEnemyCheckEnabled;
extern bool is2xStageTimer;
extern int hololiveMemberGoal;
extern int achievementGoal;
extern int endGoal;
extern int enhancementLevel;
extern bool enableDebugLogs;
extern std::string curSaveName;
extern int shopPriceMultiplier;
extern bool isItemLevelCapsEnabled;
extern bool isItemLevelLocationsEnabled;
extern bool isSkillMainWeaponSpecialRandomizationEnabled;

struct charRandoDataStruct
{
	RValue attackID;
	int attackIcon;
	RValue attack;
	RValue attackDesc;
	int specIcon;
	RValue specID;
	int specCD;
	RValue specName;
	RValue specDesc;
	std::string skillArr[3];
	RValue onCreate;
	RValue sprites;
};

std::random_device rd;
std::default_random_engine randomGenerator(rd());

std::unordered_map<locationIndexEnum, AP_NetworkItem> locationItemHintMap;

void TitleScreenCreateBefore(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
}

bool hasSentGoal = false;
int locationHintTimer = 300;
bool hasLoadedSave = false;
int serverSaveIDRequestTimer = -1;
int serverSaveID = 0;
int playerID = -1;
bool isLoadingAPSave = false;
AP_GetServerDataRequest saveIDRequest;

void InputManagerStepBefore(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	bool hasUpdated = false;
	CInstance* Self = std::get<0>(Args);

	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "InputManagerStepBefore");
	}

	if (AP_GetConnectionStatus() == AP_ConnectionStatus::Authenticated)
	{
		playerID = AP_GetPlayerID();
		if (locationItemHintMap.empty())
		{
			locationHintTimer++;
			if (locationHintTimer >= 300)
			{
				std::set<int64_t> locations;

				for (auto& locationPair : locationToNameMap)
				{
					if (!isValidLocation(locationPair.first))
					{
						continue;
					}
					locations.insert(locationPair.first);
				}

				callbackManagerInterfacePtr->LogToFile(MODNAME, "Send location scout");

				AP_SendLocationScouts(locations, 0);
				locationHintTimer = 0;
			}
		}
		
		if (!hasLoadedSave)
		{
			if (serverSaveIDRequestTimer == -1)
			{
				saveIDRequest.key = "HoloCureArchipelagoModSave" + std::to_string(AP_GetPlayerID());
				saveIDRequest.type = AP_DataType::Int;
				saveIDRequest.value = &serverSaveID;

				AP_GetServerData(&saveIDRequest);
			}
			serverSaveIDRequestTimer++;
			if (serverSaveIDRequestTimer >= 60)
			{
				if (saveIDRequest.status == AP_RequestStatus::Done)
				{
					if (serverSaveID == 0)
					{
						loggingCallback(LOG_SEVERITY_INFO, "No id found on server");
						AP_SetServerDataRequest serverSaveIDSetRequest;
						RValue saveDir;
						g_ModuleInterface->GetBuiltin("game_save_id", nullptr, NULL_INDEX, saveDir);
						std::set<int> saveIndexSet;
						for (const auto& dir : std::filesystem::directory_iterator(saveDir.ToString()))
						{
							if (dir.is_regular_file())
							{
								std::string fileName = dir.path().filename().string();
								int firstIndex = fileName.find_first_of('_');
								int lastIndex = fileName.find_last_of('_');
								if (enableDebugLogs)
								{
									callbackManagerInterfacePtr->LogToFile(MODNAME, "%s %d %d %s", fileName.c_str(), firstIndex, lastIndex, fileName.substr(firstIndex + 1, lastIndex - firstIndex - 1).c_str());
								}
								if (apPlayerName.compare(fileName.substr(firstIndex + 1, lastIndex - firstIndex - 1)) == 0)
								{
									saveIndexSet.insert(stoi(fileName.substr(lastIndex + 1, fileName.size() - 5)));
								}
							}
						}
						
						int minSaveIndex = 1;
						for (auto curIndex : saveIndexSet)
						{
							if (curIndex != minSaveIndex)
							{
								break;
							}
							minSaveIndex++;
						}
						serverSaveID = minSaveIndex;
						curSaveName = std::format("ArchipelagoSave_{}_{}.dat", apPlayerName, minSaveIndex);
						loggingCallback(LOG_SEVERITY_INFO, std::format("Server save not found. Creating new save {}", curSaveName));

						serverSaveIDSetRequest.key = "HoloCureArchipelagoModSave" + std::to_string(AP_GetPlayerID());
						serverSaveIDSetRequest.operations = { { "replace", &serverSaveID } };
						serverSaveIDSetRequest.default_value = 0;
						serverSaveIDSetRequest.type = AP_DataType::Int;
						serverSaveIDSetRequest.want_reply = false;

						AP_SetServerData(&serverSaveIDSetRequest);
					}
					else
					{
						curSaveName = std::format("ArchipelagoSave_{}_{}.dat", apPlayerName, serverSaveID);
						RValue result;
						RValue saveName[1];
						saveName[0] = curSaveName.c_str();
						origFileExistsFunc(result, Self, nullptr, 1, saveName);
						if (result.ToBoolean())
						{
							loggingCallback(LOG_SEVERITY_INFO, std::format("Loading save {}", curSaveName));
							isLoadingAPSave = true;
							RValue attackController = g_ModuleInterface->CallBuiltin("instance_find", { objAttackControllerIndex, 0 });
							if (attackController.ToInt32() < 0)
							{
								origInitialPlayerSaveLoadScript(Self, nullptr, result, 0, nullptr);
							}
							else
							{
								origLoadPlayerSaveScript(Self, nullptr, result, 0, nullptr);
							}
							isLoadingAPSave = false;
						}
						else
						{
							loggingCallback(LOG_SEVERITY_INFO, std::format("{} not found. Creating new save", curSaveName));
							origSavePlayerSaveScript(Self, nullptr, result, 0, nullptr);
						}
					}
					hasLoadedSave = true;
				}
				else if (saveIDRequest.status == AP_RequestStatus::Error)
				{
					loggingCallback(LOG_SEVERITY_ERROR, std::format("Failed to get server save id. Retrying..."));
					saveIDRequest.key = "HoloCureArchipelagoModSave" + std::to_string(AP_GetPlayerID());
					saveIDRequest.type = AP_DataType::Int;
					saveIDRequest.value = &serverSaveID;

					AP_GetServerData(&saveIDRequest);
				}
				serverSaveIDRequestTimer = 0;
			}
		}
		else
		{
			if (newConnectSendChecks)
			{
				RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
				RValue archipelagoChecks = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "archipelagoChecks" });
				if (archipelagoChecks.m_Kind != VALUE_UNDEFINED)
				{
					RValue apCheckArr = g_ModuleInterface->CallBuiltin("struct_get_names", { archipelagoChecks });
					int arrLen = g_ModuleInterface->CallBuiltin("array_length", { apCheckArr }).ToInt32();
					for (int i = 0; i < arrLen; i++)
					{
						sendAPCheck(Self, static_cast<locationIndexEnum>(std::stoi(apCheckArr[i].ToString().substr(3))));
					}
				}
				newConnectSendChecks = false;
			}

			if (endGoal != -1)
			{
				auto& curGoalLocations = goalIndexToLocationListMap[static_cast<goalIndexEnum>(endGoal)];
				bool isGoalReached = true;
				if (endGoal == goalIndexEnum_HololiveMemberStageClear || endGoal == goalIndexEnum_Achievement)
				{
					int obtainedLocationCount = 0;
					for (auto curLocation : curGoalLocations)
					{
						if (obtainedLocationSet.contains(curLocation))
						{
							obtainedLocationCount++;
						}
					}
					if (endGoal == goalIndexEnum_HololiveMemberStageClear)
					{
						isGoalReached = obtainedLocationCount >= hololiveMemberGoal;
					}
					else if (endGoal == goalIndexEnum_Achievement)
					{
						isGoalReached = obtainedLocationCount >= achievementGoal;
					}
				}
				else
				{
					for (auto curLocation : curGoalLocations)
					{
						if (!obtainedLocationSet.contains(curLocation))
						{
							isGoalReached = false;
							break;
						}
					}
				}
				
				if (isGoalReached)
				{
					if (!hasSentGoal)
					{
						AP_StoryComplete();
						hasSentGoal = true;
					}
				}
			}

			// TODO: Only do a few at a time to prevent freezing

			while (!itemIndexReceiveQueue.empty())
			{
				itemIndexEnum itemID = itemIndexReceiveQueue.front();
				itemIndexReceiveQueue.pop_front();
				if (!curObtainedItems.contains(itemID))
				{
					curObtainedItems[itemID] = 1;
				}
				else
				{
					curObtainedItems[itemID]++;
				}
				if (itemID == itemIndexEnum_EnhancementProgressiveShopUpgrade)
				{
					enhancementLevel = curObtainedItems[itemID];
					RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
					g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, shopToIDMap[itemID].c_str(), enhancementLevel });
				}
				RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
				RValue archipelagoItems = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "archipelagoItems" });
				int savedItemCount = 0;
				if (archipelagoItems.m_Kind == VALUE_UNDEFINED)
				{
					RValue apItemStruct;
					g_RunnerInterface.StructCreate(&apItemStruct);
					g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "archipelagoItems", apItemStruct });
					archipelagoItems = apItemStruct;
				}
				else
				{
					RValue apItemStruct = g_ModuleInterface->CallBuiltin("struct_get", { archipelagoItems, std::format("ap_{}", static_cast<int>(itemID)).c_str() });
					if (apItemStruct.m_Kind != VALUE_UNDEFINED)
					{
						savedItemCount = apItemStruct.ToInt32();
					}
				}

				bool hasObtained = (savedItemCount >= curObtainedItems[itemID]);

				if (!hasObtained)
				{
					g_ModuleInterface->CallBuiltin("struct_set", { archipelagoItems, std::format("ap_{}", static_cast<int>(itemID)).c_str(), curObtainedItems[itemID] });
					if (itemID >= itemIndexEnum_HoloHouse && itemID <= itemIndexEnum_TimeStage1)
					{
						// Stages + HoloCoin
						if (itemID == itemIndexEnum_HoloCoin)
						{
							int holoCoins = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "holoCoins" }).ToInt32();
							g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "holoCoins", holoCoins + 1000 });
						}
						else if (itemID == itemIndexEnum_ProgressiveStage || itemID == itemIndexEnum_ProgressiveStageHard)
						{
							RValue** args = new RValue * [3];
							RValue unlockedStages = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedStages" });
							RValue stageName;
							bool isUnlock = true;

							if (itemID == itemIndexEnum_ProgressiveStage)
							{
								if (curObtainedItems[itemID] >= 1 && curObtainedItems[itemID] <= 5)
								{
									stageName = std::format("STAGE {}", curObtainedItems[itemID]).c_str();
								}
								else
								{
									isUnlock = false;
								}
							}
							else
							{
								if (curObtainedItems[itemID] >= 1 && curObtainedItems[itemID] <= 4)
								{
									stageName = std::format("STAGE {} (HARD)", curObtainedItems[itemID]).c_str();
								}
								else
								{
									isUnlock = false;
								}
							}

							if (isUnlock)
							{
								RValue stageStr = "STAGE";
								args[0] = &unlockedStages;
								args[1] = &stageName;
								args[2] = &stageStr;
								RValue result;
								origUnlockThingScript(Self, nullptr, result, 3, args);
							}
							else
							{
								int holoCoins = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "holoCoins" }).ToInt32();
								g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "holoCoins", holoCoins + 1000 });
							}
						}
						else if (itemID == itemIndexEnum_HoloHouse)
						{
							RValue** args = new RValue * [3];
							RValue unlockedStages = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedStages" });
							RValue stageName = "HOLO HOUSE";
							RValue stageStr = "STAGE";
							args[0] = &unlockedStages;
							args[1] = &stageName;
							args[2] = &stageStr;
							RValue result;
							origUnlockThingScript(Self, nullptr, result, 3, args);
						}
						else if (itemID == itemIndexEnum_TimeStage1)
						{
							RValue** args = new RValue * [3];
							RValue unlockedStages = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedStages" });
							g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "timeModeUnlocked", true });
							RValue stageName = "TIME STAGE 1";
							RValue stageStr = "STAGE";
							args[0] = &unlockedStages;
							args[1] = &stageName;
							args[2] = &stageStr;
							RValue result;
							origUnlockThingScript(Self, nullptr, result, 3, args);
						}
					}
					else if (itemID >= itemIndexEnum_AmeliaWatson && itemID <= itemIndexEnum_HimemoriLuna)
					{
						// Characters
						RValue charArr = g_ModuleInterface->CallBuiltin("array_create", { 2 });
						RValue characterList = g_ModuleInterface->CallBuiltin("variable_global_get", { "characterList" });
						charArr[0] = characterList[itemID - itemIndexEnum_AmeliaWatson];
						charArr[1] = 1;
						RValue characters = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "characters" });
						g_ModuleInterface->CallBuiltin("array_push", { characters, charArr });
						if (g_ModuleInterface->CallBuiltin("array_length", { characters }).ToInt32() >= itemIndexEnum_HimemoriLuna - itemIndexEnum_AmeliaWatson + 1)
						{
							RValue** args = new RValue*[1];
							RValue unlockAllCharactersName = "idolgroup";
							RValue result;
							args[0] = &unlockAllCharactersName;
							origDoAchievementScript(Self, nullptr, result, 1, args);
							sendAPCheck(Self, locationIndexEnum_UnlockAllCharacters);
						}
					}
					else if (itemID >= itemIndexEnum_WamyWater && itemID <= itemIndexEnum_OwlDagger)
					{
						// Weapons
						RValue** args = new RValue * [3];
						RValue unlockedWeapons = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedWeapons" });
						RValue weaponName = weaponToIDMap[itemID].c_str();
						RValue weaponStr = "WEAPON";
						args[0] = &unlockedWeapons;
						args[1] = &weaponName;
						args[2] = &weaponStr;
						RValue result;
						origUnlockThingScript(Self, nullptr, result, 3, args);
					}
					else if (itemID >= itemIndexEnum_EnergyDrink && itemID <= itemIndexEnum_PromiseTiara)
					{
						// Items
						RValue** args = new RValue * [3];
						RValue unlockedItems = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedItems" });
						RValue itemName = itemToIDMap[itemID].c_str();
						RValue itemStr = "ITEM";
						args[0] = &unlockedItems;
						args[1] = &itemName;
						args[2] = &itemStr;
						RValue result;
						origUnlockThingScript(Self, nullptr, result, 3, args);
					}
					else if (itemID >= itemIndexEnum_ProgressiveWamyWater && itemID <= itemIndexEnum_ProgressiveOwlDagger)
					{
						// Progressive Weapon Level
						if (curObtainedItems[itemID] == 1)
						{
							RValue** args = new RValue * [3];
							RValue unlockedWeapons = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedWeapons" });
							RValue weaponName = weaponToIDMap[itemID].c_str();
							RValue weaponStr = "WEAPON";
							args[0] = &unlockedWeapons;
							args[1] = &weaponName;
							args[2] = &weaponStr;
							RValue result;
							origUnlockThingScript(Self, nullptr, result, 3, args);
						}
					}
					else if (itemID >= itemIndexEnum_ProgressiveEnergyDrink && itemID <= itemIndexEnum_ProgressivePromiseTiara)
					{
						// Progressive Item Level
						if (curObtainedItems[itemID] == 1)
						{
							RValue** args = new RValue * [3];
							RValue unlockedItems = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedItems" });
							RValue itemName = itemToIDMap[itemID].c_str();
							RValue itemStr = "ITEM";
							args[0] = &unlockedItems;
							args[1] = &itemName;
							args[2] = &itemStr;
							RValue result;
							origUnlockThingScript(Self, nullptr, result, 3, args);
						}
					}
					else if (itemID >= itemIndexEnum_SpecialAttackShopUpgrade && itemID <= itemIndexEnum_MarketingProgressiveShopUpgrade)
					{
						int saveLevel = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, shopToIDMap[itemID].c_str() }).ToInt32();
						g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, shopToIDMap[itemID].c_str(), saveLevel + 1 });
					}
					else if (itemID >= itemIndexEnum_StandardSoil && itemID <= itemIndexEnum_GarlicSeed)
					{
						RValue AP_unlockedFarm = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "AP_unlockedFarm" });
						if (AP_unlockedFarm.m_Kind == VALUE_UNDEFINED)
						{
							g_RunnerInterface.StructCreate(&AP_unlockedFarm);
							g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "AP_unlockedFarm", AP_unlockedFarm });
						}
						g_ModuleInterface->CallBuiltin("struct_set", { AP_unlockedFarm, holoHouseItemToIDMap[itemID].c_str(), true});
					}
					else if (itemID >= itemIndexEnum_ProgressiveRod && itemID <= itemIndexEnum_ProgressivePrism)
					{
						switch (itemID)
						{
							case itemIndexEnum_ProgressiveRod:
							{
								RValue rodUnlock = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "rodUnlock" });
								rodUnlock[curObtainedItems[itemID]] = true;
								break;
							}
							case itemIndexEnum_ProgressiveAxe:
							{
								g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "usingAxe", curObtainedItems[itemID] });
								break;
							}
							case itemIndexEnum_ProgressivePickaxe:
							{
								g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "usingPick", curObtainedItems[itemID] });
								break;
							}
							case itemIndexEnum_ProgressivePrism:
							{
								RValue AP_unlockedPrism = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "AP_unlockedPrism" });
								if (AP_unlockedPrism.m_Kind == VALUE_UNDEFINED)
								{
									AP_unlockedPrism = g_ModuleInterface->CallBuiltin("array_create", { 6 });
									g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "AP_unlockedPrism", AP_unlockedPrism });
								}
								AP_unlockedPrism[curObtainedItems[itemID] - 1] = true;
								break;
							}
						}
					}
					hasUpdated = true;
				}
			}
			if (hasUpdated)
			{
				RValue result;
				origSavePlayerSaveScript(Self, nullptr, result, 0, nullptr);
			}
		}
	}

	renderImguiWindow(Self);
}

bool isInSelectChar = false;

void CharSelectCreateBefore(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	isInSelectChar = true;
	RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
	RValue unlockedStages = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, "unlockedStages" });
	RValue timeModeUnlocked = g_ModuleInterface->CallBuiltin("array_contains", { unlockedStages, "TIME STAGE 1" });
	g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, "timeModeUnlocked", timeModeUnlocked });
}

void CharSelectCreateAfter(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "CharSelectCreateAfter");
	}
	isInSelectChar = false;
	CInstance* Self = std::get<0>(Args);
	RValue charInfo = getInstanceVariable(Self, GML_characterInfo);
	RValue charListByGen = getInstanceVariable(Self, GML_charListByGen);
	RValue empty = g_ModuleInterface->CallBuiltin("ds_map_find_value", { g_ModuleInterface->CallBuiltin("variable_global_get", { "characterData" }), "empty" });
	// TODO: Populate curObtainedItems with save data when game loads
	if (!curObtainedItems.contains(itemIndexEnum_AmeliaWatson))
	{
		charInfo[itemIndexEnum_AmeliaWatson - itemIndexEnum_AmeliaWatson] = empty;
		charListByGen[0][itemIndexEnum_AmeliaWatson - itemIndexEnum_AmeliaWatson] = empty;
	}
	if (!curObtainedItems.contains(itemIndexEnum_GawrGura))
	{
		charInfo[itemIndexEnum_GawrGura - itemIndexEnum_AmeliaWatson] = empty;
		charListByGen[0][itemIndexEnum_GawrGura - itemIndexEnum_AmeliaWatson] = empty;
	}
	if (!curObtainedItems.contains(itemIndexEnum_NinomaeInanis))
	{
		charInfo[itemIndexEnum_NinomaeInanis - itemIndexEnum_AmeliaWatson] = empty;
		charListByGen[0][itemIndexEnum_NinomaeInanis - itemIndexEnum_AmeliaWatson] = empty;
	}
	if (!curObtainedItems.contains(itemIndexEnum_TakanashiKiara))
	{
		charInfo[itemIndexEnum_TakanashiKiara - itemIndexEnum_AmeliaWatson] = empty;
		charListByGen[0][itemIndexEnum_TakanashiKiara - itemIndexEnum_AmeliaWatson] = empty;
	}
	if (!curObtainedItems.contains(itemIndexEnum_MoriCalliope))
	{
		charInfo[itemIndexEnum_MoriCalliope - itemIndexEnum_AmeliaWatson] = empty;
		charListByGen[0][itemIndexEnum_MoriCalliope - itemIndexEnum_AmeliaWatson] = empty;
	}
}

void CharSelectDrawBefore(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	isInSelectChar = true;
}

void CharSelectDrawAfter(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	isInSelectChar = false;
}

void AchievementsOther10After(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "AchievementsOther10After");
	}
	CInstance* Self = std::get<0>(Args);
	RValue achievementMap = getInstanceVariable(Self, GML_ACHIEVEMENTS);
	RValue achievementArr = g_ModuleInterface->CallBuiltin("ds_map_values_to_array", { achievementMap });
	int arrLen = g_ModuleInterface->CallBuiltin("array_length", { achievementArr }).ToInt32();
	for (int i = 0; i < arrLen; i++)
	{
		RValue curAchievement = achievementArr[i];
		RValue curReward = getInstanceVariable(curAchievement, GML_reward);
		if (curReward.m_Kind == VALUE_ARRAY)
		{
			curReward[1] = 0;
		}
	}
}

void ShopCreateAfter(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "ShopCreateAfter");
	}
	CInstance* Self = std::get<0>(Args);
	RValue shopItems = getInstanceVariable(Self, GML_shopItems);
	RValue playerSave = g_ModuleInterface->CallBuiltin("variable_global_get", { "PlayerSave" });
	int arrLen = g_ModuleInterface->CallBuiltin("array_length", { shopItems }).ToInt32();
	for (int i = 0; i < arrLen; i++)
	{
		RValue optionID = getInstanceVariable(shopItems[i], GML_optionID);
		RValue cost = getInstanceVariable(shopItems[i], GML_cost);
		int costArrLen = g_ModuleInterface->CallBuiltin("array_length", { cost }).ToInt32();
		for (int j = 0; j < costArrLen; j++)
		{
			cost[j] = static_cast<int>(cost[j].ToDouble() * shopPriceMultiplier / 100.0f);
		}
		if (!shopIDToIndexMap.contains(optionID.ToCString()))
		{
			continue;
		}
		RValue newOptionID = std::format("AP_{}", optionID.ToCString()).c_str();
		RValue shopItemData = g_ModuleInterface->CallBuiltin("ds_map_find_value", { playerSave, newOptionID });
		if (shopItemData.m_Kind == VALUE_UNDEFINED)
		{
			g_ModuleInterface->CallBuiltin("ds_map_set", { playerSave, newOptionID, 0 });
		}
		setInstanceVariable(shopItems[i], GML_optionID, newOptionID);
	}
	RValue result;
	origSavePlayerSaveScript(Self, nullptr, result, 0, nullptr);
}

void PlayerManagerStepBefore(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	if (enableDebugLogs)
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "PlayerManagerStepBefore");
	}
	if (is2xStageTimer)
	{
		RValue timePause = g_ModuleInterface->CallBuiltin("variable_global_get", { "timePause" });
		if (!timePause.ToBoolean())
		{
			RValue timeArr = g_ModuleInterface->CallBuiltin("variable_global_get", { "time" });
			timeArr[3] = timeArr[3].ToInt32() + 1;
		}
	}
}

void StageManagerStepBefore(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	CInstance* Self = std::get<0>(Args);
	if (is2xStageTimer)
	{
		RValue spawnRate = getInstanceVariable(Self, GML_spawnRate);
		setInstanceVariable(Self, GML_spawnRate, spawnRate.ToDouble() / 2);
	}
}

void StageManagerStepAfter(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	CInstance* Self = std::get<0>(Args);
	if (is2xStageTimer)
	{
		RValue spawnRate = getInstanceVariable(Self, GML_spawnRate);
		setInstanceVariable(Self, GML_spawnRate, spawnRate.ToDouble() * 2);
	}
}

std::unordered_set<std::string> modifiedWeaponLevel;
std::unordered_map<std::string, int> origItemAnvilMaxLevel;

void PlayerManagerDraw64Before(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	CInstance* Self = std::get<0>(Args);
	if (isItemLevelCapsEnabled && getInstanceVariable(Self, GML_paused).ToBoolean() && getInstanceVariable(Self, GML_gotAnvil).ToBoolean())
	{
		RValue playerSnapshot = getInstanceVariable(Self, GML_playerSnapshot);
		RValue attacks = getInstanceVariable(playerSnapshot, GML_attacks);
		RValue attackNames = g_ModuleInterface->CallBuiltin("ds_map_keys_to_array", { attacks });
		int attackNamesLen = g_ModuleInterface->CallBuiltin("array_length", { attackNames }).ToInt32();
		modifiedWeaponLevel.clear();
		for (int i = 0; i < attackNamesLen; i++)
		{
			RValue curAttackName = attackNames[i];
			auto weaponIndexFind = IDToProgressiveWeaponMap.find(curAttackName.ToString());
			if (weaponIndexFind == IDToProgressiveWeaponMap.end())
			{
				RValue charSelected = g_ModuleInterface->CallBuiltin("variable_global_get", { "charSelected" });
				RValue attackID = getInstanceVariable(charSelected, GML_attackID);
				if (curAttackName.ToString().compare(attackID.ToCString()) != 0)
				{
					RValue curAttack = g_ModuleInterface->CallBuiltin("ds_map_find_value", { attacks, curAttackName });
					RValue config = getInstanceVariable(curAttack, GML_config);
					if (getInstanceVariable(config, GML_optionType).ToString().compare("Weapon") == 0)
					{
						loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't get attack {}", curAttackName.ToString()));
					}
				}
				continue;
			}
			auto find = curObtainedItems.find(weaponIndexFind->second);
			if (find != curObtainedItems.end())
			{
				RValue curAttack = g_ModuleInterface->CallBuiltin("ds_map_find_value", { attacks, curAttackName });
				RValue config = getInstanceVariable(curAttack, GML_config);
				setInstanceVariable(config, GML_maxLevel, find->second);
				modifiedWeaponLevel.insert(curAttackName.ToString());
			}
			else
			{
				loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't find level cap for attack {}", curAttackName.ToString()));
			}
		}

		RValue itemMap = getInstanceVariable(Self, GML_ITEMS);
		RValue items = getInstanceVariable(Self, GML_items);
		RValue itemNames = g_ModuleInterface->CallBuiltin("variable_struct_get_names", { items });
		int itemNamesLen = g_ModuleInterface->CallBuiltin("array_length", { itemNames }).ToInt32();
		origItemAnvilMaxLevel.clear();
		for (int i = 0; i < itemNamesLen; i++)
		{
			RValue curItemName = itemNames[i];
			RValue curItem = g_ModuleInterface->CallBuiltin("ds_map_find_value", { itemMap, curItemName });
			if (!curItem.IsUndefined())
			{
				auto itemIndexFind = IDToProgressiveItemMap.find(curItemName.ToString());
				if (itemIndexFind == IDToProgressiveItemMap.end())
				{
					loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't get item {}", curItemName.ToString()));
					continue;
				}
				auto find = curObtainedItems.find(itemIndexFind->second);
				if (find != curObtainedItems.end())
				{
					origItemAnvilMaxLevel[curItemName.ToString()] = getInstanceVariable(curItem, GML_maxLevel).ToInt32();
					setInstanceVariable(curItem, GML_maxLevel, find->second);
				}
				else
				{
					loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't find level cap for item {}", curItemName.ToString()));
				}
			}
		}
	}
}

void PlayerManagerDraw64After(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	CInstance* Self = std::get<0>(Args);
	if (isItemLevelCapsEnabled && getInstanceVariable(Self, GML_paused).ToBoolean() && getInstanceVariable(Self, GML_gotAnvil).ToBoolean())
	{
		RValue playerSnapshot = getInstanceVariable(Self, GML_playerSnapshot);
		RValue attacks = getInstanceVariable(playerSnapshot, GML_attacks);
		RValue attackNames = g_ModuleInterface->CallBuiltin("ds_map_keys_to_array", { attacks });
		int attackNamesLen = g_ModuleInterface->CallBuiltin("array_length", { attackNames }).ToInt32();
		for (int i = 0; i < attackNamesLen; i++)
		{
			RValue curAttackName = attackNames[i];
			if (modifiedWeaponLevel.contains(curAttackName.ToString()))
			{
				RValue curAttack = g_ModuleInterface->CallBuiltin("ds_map_find_value", { attacks, curAttackName });
				RValue config = getInstanceVariable(curAttack, GML_config);
				setInstanceVariable(config, GML_maxLevel, 7);
			}
		}

		RValue itemMap = getInstanceVariable(Self, GML_ITEMS);
		RValue items = getInstanceVariable(Self, GML_items);
		RValue itemNames = g_ModuleInterface->CallBuiltin("variable_struct_get_names", { items });
		int itemNamesLen = g_ModuleInterface->CallBuiltin("array_length", { itemNames }).ToInt32();
		for (int i = 0; i < itemNamesLen; i++)
		{
			RValue curItemName = itemNames[i];
			if (origItemAnvilMaxLevel.contains(curItemName.ToString()))
			{
				RValue curItem = g_ModuleInterface->CallBuiltin("ds_map_find_value", { itemMap, curItemName });
				setInstanceVariable(curItem, GML_maxLevel, origItemAnvilMaxLevel[curItemName.ToString()]);
			}
		}
	}
}

void AchievementsStepBefore(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	if (popUpAPDataDeque.empty())
	{
		return;
	}

	CInstance* Self = std::get<0>(Args);
	RValue achievementPopUps = getInstanceVariable(Self, GML_achievementPopUps);
	if (g_ModuleInterface->CallBuiltin("array_length", { achievementPopUps }).ToInt32() == 0)
	{
		auto& curPopUpAPData = popUpAPDataDeque.front();
		RValue popUpStruct;
		g_RunnerInterface.StructCreate(&popUpStruct);
		setInstanceVariable(popUpStruct, GML_achievementName, curPopUpAPData.itemName.c_str());
		setInstanceVariable(popUpStruct, GML_locationName, curPopUpAPData.locationName.c_str());
		setInstanceVariable(popUpStruct, GML_playerName, curPopUpAPData.playerName.c_str());
		setInstanceVariable(popUpStruct, GML_isSending, curPopUpAPData.isSending);

		int achievementIcon = -1;
		auto find = itemNameToAssetIndexNameMap.find(curPopUpAPData.itemName);
		if (find != itemNameToAssetIndexNameMap.end())
		{
			auto indexFind = assetIndexNameToIndexMap.find(find->second);
			if (indexFind != assetIndexNameToIndexMap.end())
			{
				achievementIcon = indexFind->second;
			}
			else
			{
				loggingCallback(LOG_SEVERITY_ERROR, std::format("Couldn't find asset index for {}", find->second));
			}
		}

		setInstanceVariable(popUpStruct, GML_achievementIcon, achievementIcon);
		
		g_ModuleInterface->CallBuiltin("array_push", { achievementPopUps, popUpStruct });
		popUpAPDataDeque.pop_front();
	}
}

void CharacterDataCreateAfter(std::tuple<CInstance*, CInstance*, CCode*, int, RValue*>& Args)
{
	if (isSkillMainWeaponSpecialRandomizationEnabled)
	{
		RValue characterData = g_ModuleInterface->CallBuiltin("variable_global_get", { "characterData" });
		RValue characterList = g_ModuleInterface->CallBuiltin("variable_global_get", { "characterList" });
		std::vector<charRandoDataStruct> charRandoDataList;
		for (int i = 0; i < skillMainWeaponSpecialMapping.size(); i++)
		{
			charRandoDataStruct curCharRandoData;
			RValue charNameForMainWeapon = characterList[skillMainWeaponSpecialMapping[i].mainWeaponChar];
			RValue mainWeaponCharData = g_ModuleInterface->CallBuiltin("ds_map_find_value", { characterData, charNameForMainWeapon });
			curCharRandoData.attackID = getInstanceVariable(mainWeaponCharData, GML_attackID);
			curCharRandoData.attackIcon = getInstanceVariable(mainWeaponCharData, GML_attackIcon).ToInt32();
			curCharRandoData.attack = getInstanceVariable(mainWeaponCharData, GML_attack);
			curCharRandoData.attackDesc = getInstanceVariable(mainWeaponCharData, GML_attackDesc);
			curCharRandoData.onCreate = getInstanceVariable(mainWeaponCharData, GML_onCreate);

			RValue charNameForSpecial = characterList[skillMainWeaponSpecialMapping[i].specialChar];
			RValue specialCharData = g_ModuleInterface->CallBuiltin("ds_map_find_value", { characterData, charNameForSpecial });
			curCharRandoData.specID = getInstanceVariable(specialCharData, GML_specID);
			curCharRandoData.specIcon = getInstanceVariable(specialCharData, GML_specIcon).ToInt32();
			curCharRandoData.specCD = getInstanceVariable(specialCharData, GML_specCD).ToInt32();
			curCharRandoData.specName = getInstanceVariable(specialCharData, GML_specName);
			curCharRandoData.specDesc = getInstanceVariable(specialCharData, GML_specDesc);
			curCharRandoData.sprites = getInstanceVariable(specialCharData, GML_sprites);

			for (int j = 0; j < 3; j++)
			{
				RValue charNameForSkill = characterList[skillMainWeaponSpecialMapping[i].skillCharArr[j] / 3];
				RValue skillCharData = g_ModuleInterface->CallBuiltin("ds_map_find_value", { characterData, charNameForSkill });
				RValue skillArr = g_ModuleInterface->CallBuiltin("variable_struct_get_names", { getInstanceVariable(skillCharData, GML_perks) });
				std::vector<std::string> skillArrNames;
				for (int k = 0; k < 3; k++)
				{
					skillArrNames.push_back(skillArr[k].ToString());
				}
				std::sort(skillArrNames.begin(), skillArrNames.end());
				curCharRandoData.skillArr[j] = skillArrNames[skillMainWeaponSpecialMapping[i].skillCharArr[j] % 3];
			}
			charRandoDataList.push_back(curCharRandoData);
		}

		for (int i = 0; i < charRandoDataList.size(); i++)
		{
			RValue curChar = g_ModuleInterface->CallBuiltin("ds_map_find_value", { characterData, characterList[i] });
			setInstanceVariable(curChar, GML_attackID, charRandoDataList[i].attackID);
			setInstanceVariable(curChar, GML_attackIcon, charRandoDataList[i].attackIcon);
			setInstanceVariable(curChar, GML_attack, charRandoDataList[i].attack);
			setInstanceVariable(curChar, GML_attackDesc, charRandoDataList[i].attackDesc);
			setInstanceVariable(curChar, GML_specID, charRandoDataList[i].specID);
			setInstanceVariable(curChar, GML_specIcon, charRandoDataList[i].specIcon);
			setInstanceVariable(curChar, GML_specCD, charRandoDataList[i].specCD);
			setInstanceVariable(curChar, GML_specName, charRandoDataList[i].specName);
			setInstanceVariable(curChar, GML_specDesc, charRandoDataList[i].specDesc);
			if (!charRandoDataList[i].onCreate.IsUndefined())
			{
				setInstanceVariable(curChar, GML_onCreate, charRandoDataList[i].onCreate);
			}
			if (!charRandoDataList[i].sprites.IsUndefined())
			{
				setInstanceVariable(charRandoDataList[i].sprites[0], GML_sprite1, getInstanceVariable(curChar, GML_sprite1));
				setInstanceVariable(charRandoDataList[i].sprites[0], GML_sprite2, getInstanceVariable(curChar, GML_sprite2));
				setInstanceVariable(curChar, GML_sprites, charRandoDataList[i].sprites);
			}
			RValue skillStruct;
			g_RunnerInterface.StructCreate(&skillStruct);
			for (int j = 0; j < 3; j++)
			{
				g_RunnerInterface.StructAddInt(&skillStruct, charRandoDataList[i].skillArr[j].c_str(), 0);
			}
			setInstanceVariable(curChar, GML_perks, skillStruct);
		}
	}
}