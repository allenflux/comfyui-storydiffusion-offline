# StoryDiffusion · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Comic\_Type](#node-1) | `Comic_Type` | 6 / 0 | `IMAGE` |
| [EasyFunction\_Lite](#node-2) | `EasyFunction_Lite` | 13 / 0 | `MODEL` · `CLIP` · `STORY_CONDITIONING_1` |
| [Pre\_Translate\_prompt](#node-3) | `Pre_Translate_prompt` | 2 / 0 | `STRING` |
| [StoryDiffusion\_Apply](#node-4) | `StoryDiffusion_Apply` | 8 / 2 | `MODEL` · `DIFFCONDI` |
| [StoryDiffusion\_CLIPTextEncode](#node-5) | `StoryDiffusion_CLIPTextEncode` | 13 / 2 | `CONDITIONING` · `DIFFINFO` · `INT` |
| [StoryDiffusion\_KSampler](#node-6) | `StoryDiffusion_KSampler` | 13 / 0 | `LATENT` |

<a name="node-1"></a>

### Comic\_Type

Workflow ID `Comic_Type` · Menu `Storydiffusion`

![Comic_Type · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `scene_prompts` | `STRING` | Connected input |
| Required | `fonts_list` | `COMBO` | Dropdown |
| Required | `text_size` | `INT` | 1 to 100 |
| Required | `comic_type` | `COMBO` | Dropdown |
| Required | `split_lines` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-2"></a>

### EasyFunction\_Lite

Workflow ID `EasyFunction_Lite` · Menu `Storydiffusion`

![EasyFunction_Lite · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `repo1` | `STRING` | Text |
| Required | `repo2` | `STRING` | Text |
| Required | `unet` | `COMBO` | Dropdown |
| Required | `gguf` | `COMBO` | Dropdown |
| Required | `clip1` | `COMBO` | Dropdown |
| Required | `clip2` | `COMBO` | Dropdown |
| Required | `clip_vision1` | `COMBO` | Dropdown |
| Required | `clip_vision2` | `COMBO` | Dropdown |
| Required | `lora1` | `COMBO` | Dropdown |
| Required | `lora2` | `COMBO` | Dropdown |
| Required | `controlnet` | `COMBO` | Dropdown |
| Required | `special_mode` | `COMBO` | Dropdown |
| Required | `tag_temperature` | `FLOAT` | 0.1 to 1.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `info` | `STORY_CONDITIONING_1` | — |

<a name="node-3"></a>

### Pre\_Translate\_prompt

Workflow ID `Pre_Translate_prompt` · Menu `Storydiffusion`

![Pre_Translate_prompt · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scene_prompts` | `STRING` | Connected input |
| Required | `keep_character_name` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-4"></a>

### StoryDiffusion\_Apply

Workflow ID `StoryDiffusion_Apply` · Menu `Storydiffusion`

![StoryDiffusion_Apply · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `vae` | `VAE` | VAE |
| Required | `infer_mode` | `COMBO` | Dropdown |
| Required | `photomake_ckpt` | `COMBO` | Dropdown |
| Required | `ipadapter_ckpt` | `COMBO` | Dropdown |
| Required | `quantize_mode` | `COMBO` | Dropdown |
| Required | `lora_scale` | `FLOAT` | 0.1 to 1.0 |
| Required | `extra_function` | `STRING` | Text |
| Optional | `info` | `STORY_CONDITIONING_1` | — |
| Optional | `CLIP_VISION` | `CLIP_VISION` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `switch` | `DIFFCONDI` | — |

<a name="node-5"></a>

### StoryDiffusion\_CLIPTextEncode

Workflow ID `StoryDiffusion_CLIPTextEncode` · Menu `Storydiffusion`

![StoryDiffusion_CLIPTextEncode · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `switch` | `DIFFCONDI` | — |
| Required | `width` | `INT` | 256 to 2048 |
| Required | `height` | `INT` | 256 to 2048 |
| Required | `role_text` | `STRING` | Text |
| Required | `scene_text` | `STRING` | Text |
| Required | `pos_text` | `STRING` | Text |
| Required | `neg_text` | `STRING` | Text |
| Required | `lora_trigger_words` | `STRING` | Text |
| Required | `add_style` | `COMBO` | Dropdown |
| Required | `mask_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `extra_param` | `STRING` | Text |
| Required | `guidance_list` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `control_image` | `IMAGE` | Image batch |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `condition` | `DIFFINFO` | — |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-6"></a>

### StoryDiffusion\_KSampler

Workflow ID `StoryDiffusion_KSampler` · Menu `Storydiffusion`

![StoryDiffusion_KSampler · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `condition` | `DIFFINFO` | — |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `sa32_degree` | `FLOAT` | 0.0 to 1.0 |
| Required | `sa64_degree` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

[Node index](nodes.md)
