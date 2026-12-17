#include <Aurie/shared.hpp>
#include <YYToolkit/YYTK_Shared.hpp>
#include "CodeEvents.h"
#include "ScriptFunctions.h"
#include "ModuleMain.h"
#include "CallbackManager/CallbackManagerInterface.h"
#include "ArchipelagoMenu.h"
#include "BuiltinFunctions.h"
#include <semaphore>
using namespace Aurie;
using namespace YYTK;

RValue GMLVarIndexMapGMLHash[1001];

TRoutine origStructGetFromHashFunc;
TRoutine origStructSetFromHashFunc;
TRoutine origFileExistsFunc;
TRoutine origDSMapFindValueFunc;

CallbackManagerInterface* callbackManagerInterfacePtr = nullptr;
YYTKInterface* g_ModuleInterface = nullptr;
YYRunnerInterface g_RunnerInterface;

PFUNC_YYGMLScript origCanSubmitScoreScript = nullptr;
PFUNC_YYGMLScript origExecuteAttackScript = nullptr;
PFUNC_YYGMLScript origUnlockThingScript = nullptr;
PFUNC_YYGMLScript origNewDSMapMapSecureSaveScript = nullptr;
PFUNC_YYGMLScript origNewDSMapMapSecureLoadScript = nullptr;
PFUNC_YYGMLScript origSavePlayerSaveScript = nullptr;
PFUNC_YYGMLScript origLevelPlayerStatUpScript = nullptr;
PFUNC_YYGMLScript origLoadPlayerSaveScript = nullptr;
PFUNC_YYGMLScript origInitialPlayerSaveLoadScript = nullptr;
PFUNC_YYGMLScript origDoAchievementScript = nullptr;

using PFUNC_YYGML_CallExtensionFunction = RValue&(*)(CInstance* Self, CInstance* Other, RValue& Result, int NumArgs, void* arg5, RValue** Args);
PVOID yyGMLCallExtensionAddress = nullptr;
PFUNC_YYGML_CallExtensionFunction origYYGMLCallExtensionFunc = nullptr;

CInstance* globalInstance = nullptr;

int objInputManagerIndex = -1;
int objAttackControllerIndex = -1;
int objPlayerManagerIndex = -1;
int objPlayerIndex = -1;

RValue& YYGMLCallExtensionFunctionHookFunc(CInstance* Self, CInstance* Other, RValue& Result, int NumArgs, void* arg5, RValue** Args)
{
	if (NumArgs == 1)
	{
		// Check to make sure that this is calling the steam_get_achievement function
		RValue achievementsMap = g_ModuleInterface->CallBuiltin("variable_global_get", { "achievementsMap" });
		if (!achievementsMap.IsUndefined() && Args[0]->m_Kind == VALUE_STRING && g_ModuleInterface->CallBuiltin("ds_map_exists", { achievementsMap, *Args[0] }).ToBoolean())
		{
			Result = true;
			return Result;
		}
	}
	return origYYGMLCallExtensionFunc(Self, Other, Result, NumArgs, arg5, Args);
}

AurieStatus FindMemoryPatternAddress(const unsigned char* Pattern, const char* PatternMask, PVOID& outMemoryAddress)
{
	AurieStatus status = AURIE_SUCCESS;
	std::wstring gameName;
	if (!AurieSuccess(status = MdGetImageFilename(g_ArInitialImage, gameName)))
	{
		return status;
	}

	// Scan for pattern
	size_t patternMatch = MmSigscanModule(
		gameName.c_str(),
		Pattern,
		PatternMask
	);
	if (!patternMatch)
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Couldn't find pattern %s", Pattern);
		return AURIE_OBJECT_NOT_FOUND;
	}

	outMemoryAddress = reinterpret_cast<PVOID>(patternMatch);
	return AURIE_SUCCESS;
}

AurieStatus moduleInitStatus = AURIE_MODULE_INITIALIZATION_FAILED;

typedef void (*LPFNDLL_AP_Init)(const char*);

void initHooks()
{
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterBuiltinFunctionCallback(MODNAME, "struct_get_from_hash", nullptr, nullptr, &origStructGetFromHashFunc)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "struct_get_from_hash");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterBuiltinFunctionCallback(MODNAME, "struct_set_from_hash", nullptr, nullptr, &origStructSetFromHashFunc)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "struct_set_from_hash");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterBuiltinFunctionCallback(MODNAME, "file_exists", FileExistsBefore, nullptr, &origFileExistsFunc)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "file_exists");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterBuiltinFunctionCallback(MODNAME, "file_delete", FileDeleteBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "file_delete");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterBuiltinFunctionCallback(MODNAME, "ds_map_find_value", DsMapFindValueBefore, nullptr, &origDSMapFindValueFunc)))
	{
		LogPrint(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "ds_map_find_value");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterBuiltinFunctionCallback(MODNAME, "show_debug_message", ShowDebugMessageBefore, nullptr, nullptr)))
	{
		LogPrint(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "show_debug_message");
		return;
	}
	

	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_CanSubmitScore@gml_Object_obj_PlayerManager_Create_0", CanSubmitScoreFuncBefore, nullptr, &origCanSubmitScoreScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_CanSubmitScore@gml_Object_obj_PlayerManager_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_DoAchievement", DoAchievementBefore, nullptr, &origDoAchievementScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_DoAchievement");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_UnlockThing", UnlockThingBefore, nullptr, &origUnlockThingScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_UnlockThing");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_new_ds_map_secure_load", newDSMapSecureLoadBefore, nullptr, &origNewDSMapMapSecureLoadScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_new_ds_map_secure_load");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_new_ds_map_secure_save", newDSMapSecureSaveBefore, nullptr, &origNewDSMapMapSecureSaveScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_new_ds_map_secure_load");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_InitialPlayerSaveLoad", InitialPlayerSaveLoadBefore, InitialPlayerSaveLoadAfter, &origInitialPlayerSaveLoadScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_InitialPlayerSaveLoad");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_CheckPlayerSave", CheckPlayerSaveBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_CheckPlayerSave");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_SetFirstCharacterData", SetFirstCharacterDataBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_SetFirstCharacterData");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_SavePlayerSave", nullptr, nullptr, &origSavePlayerSaveScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_SavePlayerSave");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_CheckPastAchievements@gml_Object_obj_Achievements_Create_0", CheckPastAchievementsBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_CheckPastAchievements@gml_Object_obj_Achievements_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_TotalRefund@gml_Object_obj_Shop_Create_0", TotalRefundShopCreateBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_TotalRefund@gml_Object_obj_Shop_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_RefundPlayerStatUp@gml_Object_obj_Shop_Create_0", RefundPlayerStatUpShopCreateBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_RefundPlayerStatUp@gml_Object_obj_Shop_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_LevelPlayerStatUp@gml_Object_obj_Shop_Create_0", LevelPlayerStatUpShopCreateBefore, nullptr, &origLevelPlayerStatUpScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_LevelPlayerStatUp@gml_Object_obj_Shop_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_Confirmed@gml_Object_obj_Shop_Create_0", nullptr, ConfirmedShopCreateAfter, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_Confirmed@gml_Object_obj_Shop_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_InitRods@gml_Object_obj_Bloop_Create_0", nullptr, InitRodsBloopCreateAfter, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_InitRods@gml_Object_obj_Bloop_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_InitSoilAndSeeds@gml_Object_obj_Nemu_Create_0", nullptr, InitSoilAndSeedsNemuCreateAfter, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_InitSoilAndSeeds@gml_Object_obj_Nemu_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_inventory_add", nullptr, InventoryAddAfter, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_inventory_add");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_Confirm@gml_Object_obj_CookingPot_Create_0", ConfirmCookingPotCreateBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_Confirm@gml_Object_obj_CookingPot_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_Confirm@gml_Object_obj_Ckia_Create_0", nullptr, ConfirmCkiaCreateAfter, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_Confirm@gml_Object_obj_Ckia_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_CheckLeveling@gml_Object_obj_ForgeGather_Create_0", nullptr, CheckLevelingForgeGatherCreateAfter, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_CheckLeveling@gml_Object_obj_ForgeGather_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_Die@gml_Object_obj_Enemy_Create_0", DieEnemyCreateBefore, nullptr, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_Die@gml_Object_obj_Enemy_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_LoadPlayerSave", nullptr, nullptr, &origLoadPlayerSaveScript)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_LoadPlayerSave");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_GeneratePossibleOptions@gml_Object_obj_PlayerManager_Other_23", GeneratePossibleOptionsPlayerManagerOther23Before, GeneratePossibleOptionsPlayerManagerOther23After, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_GeneratePossibleOptions@gml_Object_obj_PlayerManager_Other_23");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_AddAttack@gml_Object_obj_PlayerManager_Other_24", nullptr, AddAttackPlayerManagerOther24After, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_AddAttack@gml_Object_obj_PlayerManager_Other_24");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterScriptFunctionCallback(MODNAME, "gml_Script_AddItem@gml_Object_obj_PlayerManager_Other_24", nullptr, AddItemPlayerManagerOther24After, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Script_AddItem@gml_Object_obj_PlayerManager_Other_24");
		return;
	}

	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_TitleScreen_Create_0", TitleScreenCreateBefore, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_TitleScreen_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_InputManager_Step_0", InputManagerStepBefore, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_InputManager_Step_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_CharSelect_Create_0", CharSelectCreateBefore, CharSelectCreateAfter)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_CharSelect_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_CharSelect_Draw_0", CharSelectDrawBefore, CharSelectDrawAfter)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_CharSelect_Draw_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_Achievements_Other_10", nullptr, AchievementsOther10After)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_Achievements_Other_10");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_Shop_Create_0", nullptr, ShopCreateAfter)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_Shop_Create_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_PlayerManager_Step_0", PlayerManagerStepBefore, nullptr)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_PlayerManager_Step_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_StageManager_Step_0", StageManagerStepBefore, StageManagerStepAfter)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_StageManager_Step_0");
		return;
	}
	if (!AurieSuccess(callbackManagerInterfacePtr->RegisterCodeEventCallback(MODNAME, "gml_Object_obj_PlayerManager_Draw_64", PlayerManagerDraw64Before, PlayerManagerDraw64After)))
	{
		DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to register callback for %s", "gml_Object_obj_PlayerManager_Draw_64");
		return;
	}

	g_RunnerInterface = g_ModuleInterface->GetRunnerInterface();
	g_ModuleInterface->GetGlobalInstance(&globalInstance);

	objInputManagerIndex = static_cast<int>(g_ModuleInterface->CallBuiltin("asset_get_index", { "obj_InputManager" }).ToInt32());
	objAttackControllerIndex = static_cast<int>(g_ModuleInterface->CallBuiltin("asset_get_index", { "obj_AttackController" }).ToInt32());
	objPlayerManagerIndex = static_cast<int>(g_ModuleInterface->CallBuiltin("asset_get_index", { "obj_PlayerManager" }).ToInt32());
	objPlayerIndex = static_cast<int>(g_ModuleInterface->CallBuiltin("asset_get_index", { "obj_Player" }).ToInt32());

	AurieStatus status = AURIE_SUCCESS;

	for (int i = 0; i < std::extent<decltype(VariableNamesStringsArr)>::value; i++)
	{
		if (!AurieSuccess(status))
		{
			DbgPrintEx(LOG_SEVERITY_ERROR, "Failed to get hash for %s", VariableNamesStringsArr[i]);
		}
		GMLVarIndexMapGMLHash[i] = std::move(g_ModuleInterface->CallBuiltin("variable_get_hash", { VariableNamesStringsArr[i] }));
	}

	moduleInitStatus = AURIE_SUCCESS;

	loadModImguiMenu();

	g_ModuleInterface->CallBuiltin("window_enable_borderless_fullscreen", { true });

	callbackManagerInterfacePtr->LogToFile(MODNAME, "Finished initializing");
}

void runnerInitCallback(FunctionWrapper<void(int)>& dummyWrapper)
{
	AurieStatus status = AURIE_SUCCESS;
	status = ObGetInterface("callbackManager", (AurieInterfaceBase*&)callbackManagerInterfacePtr);
	if (!AurieSuccess(status))
	{
		printf("Failed to get callback manager interface. Make sure that CallbackManagerMod is located in the mods/Aurie directory.\n");
		return;
	}

	callbackManagerInterfacePtr->RegisterInitFunction(initHooks);
}


EXPORTED AurieStatus ModulePreinitialize(
	IN AurieModule* Module,
	IN const fs::path& ModulePath
)
{
	AurieStatus status = AURIE_SUCCESS;
	// Gets a handle to the interface exposed by YYTK
	// You can keep this pointer for future use, as it will not change unless YYTK is unloaded.
	g_ModuleInterface = GetInterface();

	// If we can't get the interface, we fail loading.
	if (!AurieSuccess(status))
	{
		callbackManagerInterfacePtr->LogToFile(MODNAME, "Failed to get YYTK Interface");
		printf("Failed to get YYTK Interface\n");
		return AURIE_MODULE_DEPENDENCY_NOT_RESOLVED;
	}

	status = FindMemoryPatternAddress(
		UTEXT(
			"\x40\x55"							// PUSH RBP
			"\x41\x54"							// PUSH R12
			"\x41\x55"							// PUSH R13
			"\x41\x56"							// PUSH R14
			"\x41\x57"							// PUSH R15
			"\x48\x83\xEC\x50"					// SUB RSP, 0x50
			"\x48\x8D\x6C\x24\x30"				// LEA RBP => local_48, [RSP + 0x30]
			"\x48\x89\x5D\x50"					// MOV qword ptr [RBP + local_res8], RBX
			"\x48\x89\x75\x58"					// MOV qword ptr [RBP + local_res10], RSI
			"\x48\x89\x7D\x60"					// MOV qword ptr [RBP + local_res18], RDI
			"\x48\x8B\x05\x22\x19\xED\x01"		// MOV qword ptr [RBP + local_res18], RDI
		),
		"xx"
		"xx"
		"xx"
		"xx"
		"xx"
		"xxxx"
		"xxxxx"
		"xxxx"
		"xxxx"
		"xxxx"
		"xxxxxxx"
		,
		yyGMLCallExtensionAddress
	);
	if (!AurieSuccess(status))
	{
		LogPrint(LOG_SEVERITY_ERROR, "Failed to find memory address for %s", "YYGML_CallExtensionFunction");
		return AURIE_MODULE_INITIALIZATION_FAILED;
	}

	PVOID YYGMLCallExtensionFunctionTrampolineFunc = nullptr;
	status = MmCreateHook(Module, "YYGML_CallExtensionFunction", yyGMLCallExtensionAddress, YYGMLCallExtensionFunctionHookFunc, &YYGMLCallExtensionFunctionTrampolineFunc);
	origYYGMLCallExtensionFunc = static_cast<PFUNC_YYGML_CallExtensionFunction>(YYGMLCallExtensionFunctionTrampolineFunc);


	g_ModuleInterface->CreateCallback(
		Module,
		EVENT_RUNNER_INIT,
		runnerInitCallback,
		0
	);

	return AURIE_SUCCESS;
}

EXPORTED AurieStatus ModuleInitialize(
	IN AurieModule* Module,
	IN const fs::path& ModulePath
)
{
	// TODO: Add collab/super collab as checks
	// TODO: Find a way to integrate gacha
	// TODO: Clean up rules

	return moduleInitStatus;
}