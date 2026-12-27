#pragma once
#include <Aurie/shared.hpp>
#include <YYToolkit/YYTK_Shared.hpp>
#include <CallbackManager/CallbackManagerInterface.h>

#define VERSION_NUM "v0.2.9"
#define MODNAME "Holocure Archipelago Mod " VERSION_NUM

#define SOME_ENUM(DO) \
	DO(idletime) \
	DO(canControl) \
	DO(actionOnePressed) \
	DO(actionTwoPressed) \
	DO(enterPressed) \
	DO(escPressed) \
	DO(moveUpPressed) \
	DO(moveDownPressed) \
	DO(moveLeftPressed) \
	DO(moveRightPressed) \
	DO(charListByGen) \
	DO(characterInfo) \
	DO(attackIndex) \
	DO(defaultConfig) \
	DO(Attack) \
	DO(config) \
	DO(sprite_index) \
	DO(attackTime) \
	DO(duration) \
	DO(damage) \
	DO(hitLimit) \
	DO(speed) \
	DO(hitCD) \
	DO(faceCreatorDirection) \
	DO(attackCount) \
	DO(attackDelay) \
	DO(range) \
	DO(onCreate) \
	DO(customDrawScriptBelow) \
	DO(collides) \
	DO(attackID) \
	DO(optionID) \
	DO(weaponType) \
	DO(isMain) \
	DO(destroyOnHitLimit) \
	DO(levels) \
	DO(optionName) \
	DO(optionDescription) \
	DO(maxLevel) \
	DO(optionIcon) \
	DO(id) \
	DO(PERKS) \
	DO(OnApply) \
	DO(name) \
	DO(selectedLanguage) \
	DO(playerCharacter) \
	DO(ATK) \
	DO(crit) \
	DO(haste) \
	DO(SPD) \
	DO(DR) \
	DO(healMultiplier) \
	DO(food) \
	DO(weaponSize) \
	DO(charName) \
	DO(timer) \
	DO(Apply) \
	DO(Callback) \
	DO(Buffs) \
	DO(buffName) \
	DO(stacks) \
	DO(reapply) \
	DO(maxStacks) \
	DO(ApplyBuff) \
	DO(UpdateBuffIfExists) \
	DO(probability) \
	DO(buffIcon) \
	DO(selectingGen) \
	DO(selectingChar) \
	DO(selectedCharacter) \
	DO(isMelee) \
	DO(stayOnCreator) \
	DO(weapons) \
	DO(level) \
	DO(ExecuteAttack) \
	DO(direction) \
	DO(x) \
	DO(y) \
	DO(port) \
	DO(large_port) \
	DO(sprite1) \
	DO(sprite2) \
	DO(sprite3) \
	DO(attackIcon) \
	DO(attack) \
	DO(attackDesc) \
	DO(specIcon) \
	DO(specID) \
	DO(specName) \
	DO(specDesc) \
	DO(specCD) \
	DO(perks) \
	DO(pickupRange) \
	DO(CritMod) \
	DO(bonusProjectiles) \
	DO(charData) \
	DO(creator) \
	DO(enhancements) \
	DO(attacks) \
	DO(onHitEffects) \
	DO(applyWeaponSize) \
	DO(optionType) \
	DO(achievementNumber) \
	DO(achievementDescription) \
	DO(ACHIEVEMENTS) \
	DO(reward) \
	DO(shopMode) \
	DO(shopItems) \
	DO(itemArray) \
	DO(rodArray) \
	DO(inventoryValue) \
	DO(interacting) \
	DO(pauseMenu) \
	DO(cookConfirm) \
	DO(displayingInventory) \
	DO(inventorySelect) \
	DO(inventoryID) \
	DO(fanLetterID) \
	DO(spawnRate) \
	DO(cost) \
	DO(ITEMS) \
	DO(playerSnapshot) \
	DO(unlockedItems) \
	DO(gotAnvil) \
	DO(items) \
	DO(achievementPopUps) \
	DO(achievementName) \
	DO(locationName) \
	DO(playerName) \
	DO(isSending) \
	DO(achievementIcon) \
	DO(weaponLimit) \
	DO(itemLimit) \
	DO(newWeaponsContainer) \
	DO(numberOfOwnedWeapons) \
	DO(newItemsContainer) \
	DO(numberOfOwnedItems) \
	DO(haatoMode) \
	DO(sprites) \
	DO(paused)

#define MAKE_ENUM(VAR) GML_ ## VAR,
enum VariableNames
{
	SOME_ENUM(MAKE_ENUM)
};

#define MAKE_STRINGS(VAR) #VAR,
const char* const VariableNamesStringsArr[] =
{
	SOME_ENUM(MAKE_STRINGS)
};

extern int GMLVarIndexMapGMLHash[1001];
extern CInstance* globalInstance;
extern YYTKInterface* g_ModuleInterface;
extern YYRunnerInterface g_RunnerInterface;
extern CallbackManagerInterface* callbackManagerInterfacePtr;

extern TRoutine origStructGetFromHashFunc;
extern TRoutine origStructSetFromHashFunc;
extern TRoutine origFileExistsFunc;
extern TRoutine origDSMapFindValueFunc;

extern PFUNC_YYGMLScript origUnlockThingScript;
extern PFUNC_YYGMLScript origNewDSMapMapSecureSaveScript;
extern PFUNC_YYGMLScript origNewDSMapMapSecureLoadScript;
extern PFUNC_YYGMLScript origSavePlayerSaveScript;
extern PFUNC_YYGMLScript origLevelPlayerStatUpScript;
extern PFUNC_YYGMLScript origLoadPlayerSaveScript;
extern PFUNC_YYGMLScript origInitialPlayerSaveLoadScript;
extern PFUNC_YYGMLScript origDoAchievementScript;
extern PFUNC_YYGMLScript origDrawTextScribbleExtScript;

extern int objInputManagerIndex;
extern int objAttackControllerIndex;
extern int objPlayerManagerIndex;
extern int objPlayerIndex;

template<typename... Args>
void LogPrint(AurieLogSeverity severity, const char* LogFormat, Args... args)
{
	callbackManagerInterfacePtr->LogToFile(MODNAME, LogFormat, args...);
	DbgPrintEx(severity, LogFormat, args...);
}