# CM6 — CyanogenMod 6.1.2 / Android 2.2.1 / 摩托罗拉 Backflip「motus」

把 CyanogenMod 6 搬进 QEMU 的安卓模拟器，能开机、能进桌面。

![桌面](screenshots/cm6_home.png)

## 成品状态

- 系统：Android 2.2.1（SDK 8），内核 2.6.29 goldfish，CPU 模式 ARMv5（arm926）
- 桌面：CM6 自带的 ADWLauncher（Dock、快捷方式风格与 CM6 一致）
- 应用：CMParts（CM 设置）、CMWallpapers、ADWLauncher、DSPManager、FileManager、RomManager、Superuser、Torch、AndroidTerm、WirelessTether、DeskClock、Gallery3D 全部来自 CM6 原包
- `ro.modversion` 已写成 `Unofficial-CM-6.1.2-motus-beta2`，与 CM6 原机一致
- 开机动画为 CM6 原版 `bootanimation.zip`

## 怎么跑

解压后进入目录：

- Windows：双击 `run.bat`
- Linux / macOS：`./run.sh`

镜像说明：

| 文件 | 用途 |
| --- | --- |
| `images/system.img` | yaffs2 系统镜像（85M） |
| `images/kernel-qemu` | 2.6.29 goldfish 内核 |
| `images/ramdisk.img` | AOSP 2.2 原生 ramdisk |
| `images/userdata.img` | 初始 data 分区 |
| `images/sdcard.img` | 64M FAT16 存储卡 |

命令行参数（等价于脚本）：

```
emulator64-arm -avd <任意AVD> -sysdir <任意api10+的API目录> \
  -kernel images/kernel-qemu -ramdisk images/ramdisk.img \
  -system images/system.img -initdata images/userdata.img \
  -partition-size 1024 -memory 512 -no-audio -gpu off \
  -qemu -cpu arm926
```

## 已知限制

- 只支持 ARMv5（`-cpu arm926`）引导。换成 `cortex-a8` 等 ARMv7 模式，2.6.29 内核在解压后会静默停住。
- 因此 CM6 原包里的 ARMv7 二进制（framework 的 native 部分、libdvm 等）在这套引擎上跑不了，系统的 Java 框架与运行库改用与内核同代的 AOSP 2.2 官方版本，CM6 换的是应用层、桌面、开机动画与版本标识。
- 2.2 时代没有 `screencap`，截图靠直接读 `/dev/graphics/fb0`。
- 触摸注入需 2.2 版 `input`，它只支持 `text` 与 `keyevent`。

详见 `docs/移植记录.md`（取包、坏 zip 修复、yaffs2 打包器、四条失败路线与最终取舍）。
