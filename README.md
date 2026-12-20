# 始発以前

东京雨后的无人微电影。北品川、蔵前、御茶ノ水和隅田川由三维模型重建。全长 **3 分 33 秒**，29 镜，1280 × 536，24 fps。

[项目网站](https://vvvharry.github.io/tokyo-before-first-light-site/)提供构思报告、在线制作复盘和独立放映页。本地也可打开 [index.html](index.html) 浏览报告。

![圣桥望向神田川，三条线路在画面中交会](film/聖橋.jpg)

## 看成片

在 [在线播放](https://vvvharry.github.io/tokyo-before-first-light-site/watch.html)观看原片，也可从 [正式发布 v06](https://github.com/VVVHarry/tokyo-before-first-light/releases/tag/v06) 取得 MP4。视频和音轨均未转码。大小为 794,170,356 字节，约 757 MiB。正式发布仅附这份 MP4。

## 打开可编辑工程

克隆此仓库以取得源码、贴图、镜头表和剪辑工程。安装并登录 GitHub CLI，然后在仓库根目录运行下列命令。脚本从正式发布取 MP4，从 [可编辑素材 v06-editing](https://github.com/VVVHarry/tokyo-before-first-light/releases/tag/v06-editing) 取六个 Blender 场景和五条声音分轨，校验后放到对应目录。已有正确的本地文件会跳过。

```sh
python3 scripts/download-release.py
```

也可用 `python3 scripts/download-release.py film` 只取成片，或用 `python3 scripts/download-release.py edit` 只取场景及分轨。无需命令行时，按 [文件位置清单](docs/下载与文件位置.md) 手动下载即可。

用 Blender 5.3.1 从 `scene/v06/` 打开下表对应的 `.blend`，保留该目录与 `assets/` 的相对位置。使用实体视图查看几何，切到活动摄像机查看原拍摄构图。打开这些模型无需安装日文字体或启用自动运行脚本。

| 场景 | 文件 | 镜次 |
|---|---|---|
| 北品川、京急、道口 | `K.blend` | 01–10、29 |
| 隅田川与驹形桥 | `S.blend` | 11、28 |
| 蔵前街角及 A4 入口 | `E.blend` | 12 |
| 都营浅草线蔵前及 5500 形 | `A.blend` | 13–16 |
| 丸之内线御茶ノ水及 2000 系 | `M.blend` | 17–21 |
| 神田川、圣桥及 JR 御茶ノ水 | `R.blend` | 22–27 |

[声画对位工程](edit/始発以前-声画对位.blend) 引用正片和五条 48 kHz、24 位 WAV。整套下载后即可按 29 镜标记核对环境、轮轨、车门、发车音和配乐。[原创配乐《水脈》MIDI](audio/score/水脈.mid) 可独立编辑。

## 源码与资料

- [建模及动画源码](pipeline/) 和 [声音后期源码](postproduction/)
- [镜头表](docs/镜头表.csv)、[建模尺度](docs/建模尺度.md) 与 [取材笔记](docs/取材笔记.md)
- [成片复盘摘要](docs/成片复盘摘要.md) 和 [看图选帧](docs/成片复核/逐帧索引-3.jpg)
- [素材来源与使用范围](docs/来源与使用范围.md)

历史工程、原渲染帧、预演、对照短片、完整进度日志、ProRes 和交付 ZIP 保留在本地。制作笔记中的部分原证据链接适用于完整本地工程。

轨道交通旋律和标志的公开发行权利仍需核实。
