# StoryDiffusion · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<a name="group-1"></a>

### Storydiffusion

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Comic\_Type](ports-01.md#node-1) | `Comic_Type` | 6 / 0 | `IMAGE` |
| [EasyFunction\_Lite](ports-01.md#node-2) | `EasyFunction_Lite` | 13 / 0 | `MODEL` · `CLIP` · `STORY_CONDITIONING_1` |
| [Pre\_Translate\_prompt](ports-01.md#node-3) | `Pre_Translate_prompt` | 2 / 0 | `STRING` |
| [StoryDiffusion\_Apply](ports-01.md#node-4) | `StoryDiffusion_Apply` | 8 / 2 | `MODEL` · `DIFFCONDI` |
| [StoryDiffusion\_CLIPTextEncode](ports-01.md#node-5) | `StoryDiffusion_CLIPTextEncode` | 13 / 2 | `CONDITIONING` · `DIFFINFO` · `INT` |
| [StoryDiffusion\_KSampler](ports-01.md#node-6) | `StoryDiffusion_KSampler` | 13 / 0 | `LATENT` |
