# StoryDiffusion · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### Storydiffusion

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Comic\_Type](ports-01.md#node-1) | `Comic_Type` | 6 / 0 | `IMAGE` |
| [EasyFunction\_Lite](ports-01.md#node-2) | `EasyFunction_Lite` | 13 / 0 | `MODEL` · `CLIP` · `STORY_CONDITIONING_1` |
| [Pre\_Translate\_prompt](ports-01.md#node-3) | `Pre_Translate_prompt` | 2 / 0 | `STRING` |
| [StoryDiffusion\_Apply](ports-01.md#node-4) | `StoryDiffusion_Apply` | 8 / 2 | `MODEL` · `DIFFCONDI` |
| [StoryDiffusion\_CLIPTextEncode](ports-01.md#node-5) | `StoryDiffusion_CLIPTextEncode` | 13 / 2 | `CONDITIONING` · `DIFFINFO` · `INT` |
| [StoryDiffusion\_KSampler](ports-01.md#node-6) | `StoryDiffusion_KSampler` | 13 / 0 | `LATENT` |
