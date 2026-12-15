# StoryDiffusion

简体中文 · [English](README.en.md)

## 简介

用 StoryDiffusion 把一组场景提示词编排成连续画面，在多格漫画中维持角色特征的一致性。

**主要功能**

- 分开描述固定角色和各幕场景
- 用 `comic_type` 选择漫画分格版式
- 自定义对白字体、字号和换行

<details>
<summary>常用参数的可选值</summary>

- [StoryDiffusion\_Apply](docs-cn/ports-01.md#node-4) · `infer_mode`  
  `story` · `classic` · `flux_pulid` · `infiniteyou` · `uno` · `realcustom` · `instant_character` · `dreamo` · `qwen_image` · `flux_omi` · `bagel_edit` · `story_maker` · `story_and_maker` · `consistory` · `kolor_face` · `msdiffusion`
- [StoryDiffusion\_Apply](docs-cn/ports-01.md#node-4) · `quantize_mode`  
  `fp8` · `nf4` · `fp16`
- [StoryDiffusion\_KSampler](docs-cn/ports-01.md#node-6) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal`

</details>

<a name="catalog"></a>

[查看全部 6 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>把分镜排成多格漫画</summary>

把角色设定和各格的场景描述分开编写，让同一角色在不同画面中保留辨识特征。采样后选择漫画版式，安排分格和对白。

相关节点　[StoryDiffusion\_Apply](docs-cn/ports-01.md#node-4) · [StoryDiffusion\_CLIPTextEncode](docs-cn/ports-01.md#node-5) · [StoryDiffusion\_KSampler](docs-cn/ports-01.md#node-6) · [Comic\_Type](docs-cn/ports-01.md#node-1)

![把分镜排成多格漫画](docs-cn/art/workflow.svg)

![StoryDiffusion_Apply 接线图](docs-cn/art/node-004.svg)

</details>

<details>
<summary>提取分镜文字</summary>

解析带有 `#` 和 `[NC]` 标记的两行分镜，关闭 `keep_character_name` 以省略角色名。

示例节点　[Pre\_Translate\_prompt](docs-cn/ports-01.md#node-3)

![提取分镜文字](docs-cn/art/node-003.svg)

</details>

<details>
<summary>从文字生成连续四格分镜</summary>

![从文字生成连续四格分镜](images/storytxt2img.png)

</details>

<details>
<summary>在同一画面中安排两个角色</summary>

![在同一画面中安排两个角色](images/msdiffusion_txt2img_2role1img.png)

</details>

## ComfyUI 工作流

[提取分镜文字 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/170-story-scene-text.json)

预览文本应包含 `blue-river`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-storydiffusion-offline@2.0.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `StoryDiffusion_KSampler`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
