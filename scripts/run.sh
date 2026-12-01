#!/bin/bash
# CM6 / Android 2.2.1 QEMU 启动脚本
# 需要先把 EMU 换成本机的 emulator 可执行文件路径
EMU="${EMU:-../../emu/t24/tools/emulator64-arm}"
AVD="${AVD:-cm6}"
APIDIR="${APIDIR:-../../cm10/api16/armeabi-v7a}"
HERE="$(cd "$(dirname "$0")" && pwd)"

"$EMU" -avd "$AVD" -sysdir "$APIDIR" \
  -kernel "$HERE/images/kernel-qemu" \
  -ramdisk "$HERE/images/ramdisk.img" \
  -system "$HERE/images/system.img" \
  -initdata "$HERE/images/userdata.img" \
  -sdcard "$HERE/images/sdcard.img" \
  -partition-size 1024 -memory 512 \
  -no-audio -gpu off \
  -qemu -cpu arm926
