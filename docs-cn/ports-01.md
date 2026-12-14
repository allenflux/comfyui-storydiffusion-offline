# ComfyUI\_StoryDiffusion · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Comic\_Type](#node-1) | `Comic_Type` | 6 / 0 | `IMAGE` |
| [EasyFunction\_Lite](#node-2) | `EasyFunction_Lite` | 13 / 0 | `MODEL` · `CLIP` · `STORY_CONDITIONING_1` |
| [Pre\_Translate\_prompt](#node-3) | `Pre_Translate_prompt` | 2 / 0 | `STRING` |
| [StoryDiffusion\_Apply](#node-4) | `StoryDiffusion_Apply` | 8 / 2 | `MODEL` · `DIFFCONDI` |
| [StoryDiffusion\_CLIPTextEncode](#node-5) | `StoryDiffusion_CLIPTextEncode` | 13 / 2 | `CONDITIONING` · `DIFFINFO` · `INT` |
| [StoryDiffusion\_KSampler](#node-6) | `StoryDiffusion_KSampler` | 13 / 0 | `LATENT` |

<a name="node-1"></a>

### Comic\_Type

工作流标识 `Comic_Type`　·　菜单 `Storydiffusion`

```mermaid
flowchart LR
    N["Comic_Type"]
    A["image · IMAGE<br/>scene_prompts · STRING<br/>fonts_list · COMBO<br/>text_size · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `scene_prompts` | `STRING` | 接线输入 |
| 必填 | `fonts_list` | `COMBO` | 下拉选项 |
| 必填 | `text_size` | `INT` | 1 ～ 100 |
| 必填 | `comic_type` | `COMBO` | 下拉选项 |
| 必填 | `split_lines` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### EasyFunction\_Lite

工作流标识 `EasyFunction_Lite`　·　菜单 `Storydiffusion`

```mermaid
flowchart LR
    N["EasyFunction_Lite"]
    A["repo1 · STRING<br/>repo2 · STRING<br/>unet · COMBO<br/>gguf · COMBO<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>info · STORY_CONDITIONING_1"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `repo1` | `STRING` | 文本 |
| 必填 | `repo2` | `STRING` | 文本 |
| 必填 | `unet` | `COMBO` | 下拉选项 |
| 必填 | `gguf` | `COMBO` | 下拉选项 |
| 必填 | `clip1` | `COMBO` | 下拉选项 |
| 必填 | `clip2` | `COMBO` | 下拉选项 |
| 必填 | `clip_vision1` | `COMBO` | 下拉选项 |
| 必填 | `clip_vision2` | `COMBO` | 下拉选项 |
| 必填 | `lora1` | `COMBO` | 下拉选项 |
| 必填 | `lora2` | `COMBO` | 下拉选项 |
| 必填 | `controlnet` | `COMBO` | 下拉选项 |
| 必填 | `special_mode` | `COMBO` | 下拉选项 |
| 必填 | `tag_temperature` | `FLOAT` | 0.1 ～ 1.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `info` | `STORY_CONDITIONING_1` | — |

<a name="node-3"></a>

### Pre\_Translate\_prompt

工作流标识 `Pre_Translate_prompt`　·　菜单 `Storydiffusion`

```mermaid
flowchart LR
    N["Pre_Translate_prompt"]
    A["scene_prompts · STRING<br/>keep_character_name · BOOLEAN"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scene_prompts` | `STRING` | 接线输入 |
| 必填 | `keep_character_name` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-4"></a>

### StoryDiffusion\_Apply

工作流标识 `StoryDiffusion_Apply`　·　菜单 `Storydiffusion`

```mermaid
flowchart LR
    N["StoryDiffusion_Apply"]
    A["model · MODEL<br/>vae · VAE<br/>infer_mode · COMBO<br/>photomake_ckpt · COMBO<br/>另有 4 项"] -->|必填| N
    B["info · STORY_CONDITIONING_1<br/>CLIP_VISION"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>switch · DIFFCONDI"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `infer_mode` | `COMBO` | 下拉选项 |
| 必填 | `photomake_ckpt` | `COMBO` | 下拉选项 |
| 必填 | `ipadapter_ckpt` | `COMBO` | 下拉选项 |
| 必填 | `quantize_mode` | `COMBO` | 下拉选项 |
| 必填 | `lora_scale` | `FLOAT` | 0.1 ～ 1.0 |
| 必填 | `extra_function` | `STRING` | 文本 |
| 可选 | `info` | `STORY_CONDITIONING_1` | — |
| 可选 | `CLIP_VISION` | `CLIP_VISION` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `switch` | `DIFFCONDI` | — |

<a name="node-5"></a>

### StoryDiffusion\_CLIPTextEncode

工作流标识 `StoryDiffusion_CLIPTextEncode`　·　菜单 `Storydiffusion`

```mermaid
flowchart LR
    N["StoryDiffusion_CLIPTextEncode"]
    A["clip · CLIP<br/>switch · DIFFCONDI<br/>width · INT<br/>height · INT<br/>另有 9 项"] -->|必填| N
    B["image · IMAGE<br/>control_image · IMAGE"] -->|可选| N
    N -->|输出| Z["positive · CONDITIONING<br/>negative · CONDITIONING<br/>condition · DIFFINFO<br/>width · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `switch` | `DIFFCONDI` | — |
| 必填 | `width` | `INT` | 256 ～ 2048 |
| 必填 | `height` | `INT` | 256 ～ 2048 |
| 必填 | `role_text` | `STRING` | 文本 |
| 必填 | `scene_text` | `STRING` | 文本 |
| 必填 | `pos_text` | `STRING` | 文本 |
| 必填 | `neg_text` | `STRING` | 文本 |
| 必填 | `lora_trigger_words` | `STRING` | 文本 |
| 必填 | `add_style` | `COMBO` | 下拉选项 |
| 必填 | `mask_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `extra_param` | `STRING` | 文本 |
| 必填 | `guidance_list` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `control_image` | `IMAGE` | 图像批次 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `condition` | `DIFFINFO` | — |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-6"></a>

### StoryDiffusion\_KSampler

工作流标识 `StoryDiffusion_KSampler`　·　菜单 `Storydiffusion`

```mermaid
flowchart LR
    N["StoryDiffusion_KSampler"]
    A["model · MODEL<br/>seed · INT<br/>steps · INT<br/>cfg · FLOAT<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `condition` | `DIFFINFO` | — |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `sa32_degree` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sa64_degree` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)
