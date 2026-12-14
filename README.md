<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="StoryDiffusion · 让同一角色贯穿多格漫画"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/170-story-scene-text.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用 StoryDiffusion 把一组场景提示词编排成连续画面，在多格漫画中维持角色特征的一致性。节点覆盖提示词预处理、条件编码、采样和漫画排版。

## 使用示例

![编写角色和分镜描述 → 编码各格提示词 → 采样生成连续画面 → 排版为多格漫画](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **2.0.5**　·　**6** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-storydiffusion-offline@2.0.5 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Comic\_Type**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Comic\_Type](docs-cn/ports-01.md#node-1) | `Comic_Type` | 6 / 0 | `IMAGE` |
| [EasyFunction\_Lite](docs-cn/ports-01.md#node-2) | `EasyFunction_Lite` | 13 / 0 | `MODEL` · `CLIP` · `STORY_CONDITIONING_1` |
| [Pre\_Translate\_prompt](docs-cn/ports-01.md#node-3) | `Pre_Translate_prompt` | 2 / 0 | `STRING` |
| [StoryDiffusion\_Apply](docs-cn/ports-01.md#node-4) | `StoryDiffusion_Apply` | 8 / 2 | `MODEL` · `DIFFCONDI` |
| [StoryDiffusion\_CLIPTextEncode](docs-cn/ports-01.md#node-5) | `StoryDiffusion_CLIPTextEncode` | 13 / 2 | `CONDITIONING` · `DIFFINFO` · `INT` |
| [StoryDiffusion\_KSampler](docs-cn/ports-01.md#node-6) | `StoryDiffusion_KSampler` | 13 / 0 | `LATENT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-storydiffusion-offline

Offline-ready, memory-guarded repackaging of [ComfyUI_StoryDiffusion](https://github.com/smthemex/ComfyUI_StoryDiffusion) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`17` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `139` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `35` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `3` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
