@echo off
rem CM6 / Android 2.2.1 QEMU 启动脚本
set EMU=..\..\emu\t24\tools\emulator64-arm.exe
if not exist "%EMU%" set EMU=emulator.exe
"%EMU%" -avd cm6 -sysdir ..\..\cm10\api16\armeabi-v7a ^
 -kernel images\kernel-qemu -ramdisk images\ramdisk.img ^
 -system images\system.img -initdata images\userdata.img ^
 -sdcard images\sdcard.img -partition-size 1024 -memory 512 ^
 -no-audio -gpu off -qemu -cpu arm926
