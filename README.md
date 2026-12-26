# agk2desking

[中文](README.md) | [English](README.en.md)

agk2desking 是一个面向办公家具销售、设计和运营团队的 Agent Skill 和 Python 命令行工具。给它一段客户需求、办公室现场照或产品实拍，就能通过 AIGOKEY 规划画面、生成或编辑图片，再把选定的图做成视频。成品保存到本地，当前版本为 `0.4.0`。

第一次使用可以先[安装](#安装)并[本地预演](#本地预演)。已配置好技能的用户可以直接试试[会议室选色](#会议室选色)。

## 从手头的资料开始

| 你手上有 | 可以怎么做 | 交付前看什么 |
| --- | --- | --- |
| 客户简报或勘察记录 | 整理已确认条件、待追问事项，写提案或分镜 | 同时到岗人数、实测尺寸、资料来源 |
| 空办公室照片和桌椅实拍 | 在指定区域摆入一组工位，保留原有柱位、地毯和走道 | 席位数、桌脚、屏风接缝、通道 |
| 客户选中的方案和色板 | 固定机位和布局，只换桌面饰面或坐垫颜色，另存 B 版 | 除指定部件外，其他细节是否变化 |
| 单品照片和规格表 | 制作白底主图、场景图、详情文案，按清单批量上新 | 型号、连接件、脚轮和卖点依据 |
| 已批准的场景图 | 直接用作首帧，制作竖屏新品短片或横屏展会镜头 | 画幅、裁切、运镜中的部件变形 |

## 安装

需要 **Python 3.10+**。仓库已包含 `agk2llm`、`agk2img` 和 `agk2video` 三个客户端。以下是 Windows PowerShell 示例。

```powershell
git clone https://github.com/wonder-o/agk2desking.git
Set-Location agk2desking
```

- **在 Codex 里用**，将完整的 `agk2desking` 文件夹复制到 `~/.codex/skills/`。自定义了 `CODEX_HOME` 时，复制到该目录下的 `skills/`。确认 `skills/agk2desking/SKILL.md` 直接存在，重新打开会话，输入 `$` 查找 `agk2desking`。
- **只用命令行**，在仓库根目录执行下文命令即可。macOS 和 Linux 上可将 `python` 换成 `python3`。
- **本地缩放和圈注检查**需要 Pillow，按需运行 `python -m pip install Pillow`。

## 本地预演

不用 API Key 就能先检查一次完整请求。下面的命令会显示三个阶段的模型、图片输出路径和视频参数。

```powershell
python -X utf8 scripts/agk2desking.py run --prompt "小会议室，浅橡木圆桌和四把灰蓝色椅子，镜头缓慢推向桌面。" --out-dir output/meeting-v1 --video-model muse-video --duration 8 --ratio 16:9 --dry-run
```

核对输出中的 `"dry_run": true`、`"seconds": "8"` 和 `"aspect_ratio": "16:9"`。`{image_prompt}`、`{video_prompt}` 和示例首帧地址是占位值。预演不联网、不上传素材，也不会生成图片、视频或报价。

## 配置 AIGOKEY

在 [AIGOKEY 官网](https://www.aigokey.com) 创建 API Key。三个客户端共用一个 Key，固定网关为 `https://llm.aigokey.com`。

```powershell
python -X utf8 scripts/agk2desking.py configure --prompt-key
python -X utf8 scripts/agk2desking.py doctor
```

在终端隐藏输入 Key，配置默认保存在 `~/.agk2desking/config.json`。也可设置环境变量 `AGK2DESKING_API_KEY`，已保存的 Key 优先。`doctor` 只检查本地配置，余额和模型权限请在平台确认。请勿把 Key 发到聊天中或提交到仓库。

> **费用与隐私**　正式调用会向 AIGOKEY 发送提示词和相关素材。文字规划、图片和视频都可能单独计费。上传前请确认素材授权，遮挡客户姓名、合同价、门禁信息和屏幕内容。

## 在 Codex 中使用

用 `$agk2desking` 指定技能。多图任务按顺序附图，写明每张图决定什么、哪些细节必须保留、做到哪一步停。以下示例可分别复制到对话中。

### 会议室选色

不需要参考图。先出一张样图，确认桌脚和椅子数量，再发第二条。

> $agk2desking 生成一张 1536x1024 横向概念图，给客户讨论小会议室配色。浅橡木圆桌居中，四把灰蓝色四脚椅均匀围坐，右侧窗光，白墙，无字无人。只出一张图，保存为 meeting_A.png，返回路径，不做视频。

> $agk2desking 以 meeting_A.png 为底图，只把四把椅子的坐垫改成橄榄绿。保留靠背、椅腿、桌面、光线和机位。另存为 meeting_B.png，保留原图。完成后停下等我选版。

### 用现场照做工位提案

依次附上现场照、桌组照片和椅子实拍。客户说想换木色时，第二轮只改桌面，方便对照。

> $agk2desking 图 1 是办公室现场，只在窗边放一组六人对坐工位，每排三席。图 2 决定桌组造型，保留黑色斜脚和浅木面。图 3 只参考灰椅。保留图 1 的柱位、地毯、走道和拍摄角度。只出一张 A.png，等我确认。

> $agk2desking 以 A.png 为底图，新附的胡桃木色板只用于桌面。黑脚、灰椅、屏风和机位不变。另存 B.png，再用两句话比较两版的冷暖和明暗，不评价价格。

### 用定稿图制作新品短片

附上已裁成 9:16 的网椅场景图。Agent 可以跳过规划和出图，直接调用视频客户端。

> $agk2desking 用 C07_approved.png 作首帧，直接生成一条 muse-video 竖屏视频，9:16，6 秒。镜头缓慢推近椅背网纹，椅子不转动，最后一秒停稳。不要重新出图。保存为 C07_06s.mp4，返回任务号和文件路径。

## 命令行与模型

| 阶段 | 内置默认模型 | 单独调用 | 完整流程中的模型参数 |
| --- | --- | --- | --- |
| 需求分析与提示词规划 | `gpt-6.3-astra` | `agk2llm.py plan` | `--llm-model` |
| 生成、编辑与批量处理图片 | `gpt-image-flash` | `agk2img.py generate / edit / batch` | `--image-model` |
| 视频创建、查询与下载 | `muse-video` | `agk2video.py create / get / wait` | `--video-model` |

本次命令指定的模型优先，其次是已保存的设置，最后使用内置默认值。运行 `python -X utf8 scripts/agk2desking.py run --help` 查看可选型号和参数。

### 一张图接一段视频

确认要连续生成时，去掉[本地预演](#本地预演)命令末尾的 `--dry-run`。正式 `run` 会依次规划、生成或编辑一张图、上传该图、创建视频并下载。**需要先选图时，请分步调用。** 在 `--prompt` 中写“等我确认”不会让 `run` 暂停。

- 用 `--prompt-file brief.txt` 读取 UTF-8 需求。可重复传入 `--image`，图片按顺序参与规划和编辑。已有定稿图只做视频时，直接用视频客户端。
- 用 `--image-prompt` 和 `--video-prompt` 指定对应阶段的定稿词。`run` 仍会调用规划模型。尺寸、画幅和时长需显式传参。
- 图片用 `--size` 指定像素尺寸。横图 `1536x1024` 为 3:2，接 16:9 视频时请预留裁切空间。生成图默认作首帧，可用 `--video-role reference_image` 参考外观，或用 `--video-role last_frame` 指定尾帧。
- `muse-video` 默认 10 秒，支持 1–10 秒，不传 `--resolution`。请求 11–60 秒时会向上选用 20、30、40、50 或 60 秒的固定时长型号。**请求 12 秒实际会选 20 秒**，提交前请核对。

### 分步生成与编辑

下面两条命令会分别提交图片任务。先检查 A 版，再决定是否执行第二条。两步都不会创建视频。

```powershell
python -X utf8 scripts/agk2img.py generate --prompt "浅橡木圆桌，四把灰蓝色四脚椅，右侧窗光，白墙" --size 1536x1024 --out output/meeting_A.png
python -X utf8 scripts/agk2img.py edit --image output/meeting_A.png --prompt "只把四把椅子的坐垫改成橄榄绿，保留其他细节和机位" --size 1536x1024 --out output/meeting_B.png
```

批量上新时可用 `agk2img.py batch` 读取 JSONL 清单，每行一个任务。多镜头展会片可先用 `agk2llm.py plan` 写分镜，再按镜头分别制作。已选图片的上传、视频创建和下载命令见[分步调用说明](references/run.md)。

## 输出文件与中断恢复

完整 `run` 将文件写入 `--out-dir` 指定的目录。新版本请换一个目录，已有同名结果时程序会停止，避免覆盖。

| 文件 | 用途 |
| --- | --- |
| `plan.json` | 原始需求、模型和实际使用的图片与视频提示词 |
| `image.png`、`image.manifest.json` | 图片成品和图片任务记录 |
| `video-task.json` | 服务返回任务号时保存的视频编号和型号 |
| `video.mp4` | 下载完成的视频 |

超时后远程任务可能仍在执行。用原 Key 和原任务号续查，以下两条命令按需选用，替换对应的任务号。

```powershell
python -X utf8 scripts/agk2img.py wait --task-id IMAGE_TASK_ID
python -X utf8 scripts/agk2video.py wait VIDEO_TASK_ID --download recovered.mp4
```

图片缺少本地输出记录时，加上 `--out recovered.png`。没拿到任务号时，先核对本地记录和平台任务，避免重复计费。只缺视频时，可沿用已确认的图片。

## 交付检查与项目资料

发给客户前，逐项检查桌椅数量、左右方向、连接件和视频中的结构变化。概念图请明确标注，尺寸和通道净距以实测及图纸为准，颜色以实物色板为准。对外只分享选定成品，保留配置和任务记录供内部使用。

[技能说明](SKILL.md) · [调用说明](references/run.md) · [图片 API](references/api-contract.md) · [视频 API](references/api-reference.md) · [agk2img 项目](https://github.com/wonder-o/agk2img-skill) · [agk2img 组件许可证](LICENSE-agk2img.txt)
