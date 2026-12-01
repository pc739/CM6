#!/bin/bash
# 用宿主编出的 mkyaffs2image 把目录打成 yaffs2 镜像
# 依赖：aosp-mirror/platform_external_yaffs2 源码 + private/android_filesystem_config.h 桩
set -e
DIR="$1"; OUT="$2"
[ -z "$OUT" ] && { echo "用法: $0 <目录> <输出.img>"; exit 1; }
mkyaffs2image "$DIR" "$OUT"
ls -lh "$OUT"
