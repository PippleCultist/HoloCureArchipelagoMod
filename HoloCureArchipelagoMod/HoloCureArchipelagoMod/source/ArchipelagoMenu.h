#pragma once
#include "ModuleMain.h"
#include <Aurie/shared.hpp>
#include <YYToolkit/YYTK_Shared.hpp>
#include "Constants.h"

struct logData
{
	AurieLogSeverity logLevel;
	std::string logMessage;

	logData() : logLevel(LOG_SEVERITY_INFO)
	{
	}

	logData(AurieLogSeverity logLevel, std::string logMessage) : logLevel(logLevel), logMessage(logMessage)
	{
	}
};

struct popUpAPData
{
	std::string locationName;
	std::string itemName;
	std::string playerName;
	bool isSending;

	popUpAPData() : isSending(false)
	{
	}

	popUpAPData(std::string locationName, std::string itemName, std::string playerName, bool isSending) : locationName(locationName), itemName(itemName), playerName(playerName), isSending(isSending)
	{
	}
};

struct charRandoData
{
	itemIndexEnum mainWeaponChar;
	itemIndexEnum skillCharArr[3];
	itemIndexEnum specialChar;
	charRandoData() : mainWeaponChar(itemIndexEnum_HoloHouse), specialChar(itemIndexEnum_HoloHouse)
	{
		skillCharArr[0] = itemIndexEnum_HoloHouse;
		skillCharArr[1] = itemIndexEnum_HoloHouse;
		skillCharArr[2] = itemIndexEnum_HoloHouse;
	}

	charRandoData(itemIndexEnum mainWeaponChar, itemIndexEnum skillOneChar, itemIndexEnum skillTwoChar, itemIndexEnum skillThreeChar, itemIndexEnum specialChar) :
		mainWeaponChar(mainWeaponChar), specialChar(specialChar)
	{
		skillCharArr[0] = skillOneChar;
		skillCharArr[1] = skillTwoChar;
		skillCharArr[2] = skillThreeChar;
	}
};

void sendAPCheck(CInstance* Self, locationIndexEnum sendLocationIndex);
void loggingCallback(AurieLogSeverity logLevel, std::string logMessage);

bool isValidLocation(locationIndexEnum sendLocationIndex);
bool CreateDeviceD3D(HWND hWnd);
void CleanupDeviceD3D();
void CreateRenderTarget();
void CleanupRenderTarget();
void renderImguiWindow(CInstance* Self);

void initArchipelago();
void loadModImguiMenu();