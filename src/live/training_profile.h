#pragma once

void TrainingProfile_Read();
void TrainingProfile_Reset();
void TrainingProfile_Frame();
void TrainingProfile_Save();
bool TrainingProfile_IsLocal(int controllerIndex);
bool TrainingProfile_CopyToHost(unsigned char *destination);
