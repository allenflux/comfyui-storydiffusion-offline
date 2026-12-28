# comfyui-storydiffusion-offline 2.0.5

基于 2.0.4 版本的离线包，源包 SHA-256 为 `95f0977d57c6bf24631e191ee27bc49405e202e9d1ff1be29db62ea8ee895da2`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

# comfyui-storydiffusion-offline 2.0.4

本版本适用于 Linux x86_64、CPython 3.12、ComfyUI 0.48.1。使用 `--mode local --no-deps --exit-on-fail`，解压到独立节点目录。

本版保留 6 项原有图节点 ID。独立断网启动、节点定义和摘要以实际发布的运行报告为准。启动验证不涵盖所有模型或外部服务。授权说明和基线摘要见 DISTRIBUTION.md。请保留各组件的许可。

## 基线打包记录

# 本地隔离复测 2.0.3

原包 comfyui-storydiffusion-offline-2.0.2.zip，SHA-256 971975390d5b53e91059f64e40004f05989669132e1e71cf1e7a505700d88dcc。将原 MultiControlNetModel 和 FluxControlNetModel 系列导入更新到 diffusers.models.controlnets。本地测试环境为 CPU、2.5 GiB、断网、Diffusers 0.43.0。未验证推理、显存、工作流或分发许可，仅供本地复测。

# Packaging & Hardening Summary — `comfyui-storydiffusion-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-storydiffusion-offline` |
| Version | `2.0.2` |
| PublisherId | `allenflux` |
| Upstream Source | `https://github.com/smthemex/ComfyUI_StoryDiffusion` (`unknown`) |
| Python Files Modified | `49` / `239` |
| OOM Preflight Call Sites Guarded | `17` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `139` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `35` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `4` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZIP 候选版本为 `2.0.2`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。

## Security Hardening (2.0.6, 2026-12-26)

- Replaced unbounded `urllib.request.urlopen` in `PuLID/eva_clip/pretrained.py` with bounded atomic download (30s socket / 600s wall-clock / 4 GiB cap).
