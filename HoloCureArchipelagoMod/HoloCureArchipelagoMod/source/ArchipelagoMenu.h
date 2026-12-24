#pragma once
#include "ModuleMain.h"
#include <Aurie/shared.hpp>
#include <YYToolkit/YYTK_Shared.hpp>

enum locationIndexEnum;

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

void sendAPCheck(CInstance* Self, locationIndexEnum sendLocationIndex);
void loggingCallback(AurieLogSeverity logLevel, std::string logMessage);

bool CreateDeviceD3D(HWND hWnd);
void CleanupDeviceD3D();
void CreateRenderTarget();
void CleanupRenderTarget();
void renderImguiWindow(CInstance* Self);

void initArchipelago();
void loadModImguiMenu();