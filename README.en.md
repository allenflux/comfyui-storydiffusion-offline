# StoryDiffusion

[简体中文](README.md) · English

## About

Turn a sequence of scene prompts into comic panels with consistent characters, then lay out the panels and captions on a page.

**Features**

- Separate character descriptions and scene prompts
- Panel layouts selectable with `comic_type`
- Custom dialogue fonts, text size and line breaks

<details>
<summary>Supported options for common parameters</summary>

- [StoryDiffusion\_Apply](docs-en/ports-01.md#node-4) · `infer_mode`  
  `story` · `classic` · `flux_pulid` · `infiniteyou` · `uno` · `realcustom` · `instant_character` · `dreamo` · `qwen_image` · `flux_omi` · `bagel_edit` · `story_maker` · `story_and_maker` · `consistory` · `kolor_face` · `msdiffusion`
- [StoryDiffusion\_Apply](docs-en/ports-01.md#node-4) · `quantize_mode`  
  `fp8` · `nf4` · `fp16`
- [StoryDiffusion\_KSampler](docs-en/ports-01.md#node-6) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal`

</details>

<a name="catalog"></a>

[Browse all 6 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Turn a storyboard into comic panels</summary>

1. Describe the characters and scenes.
2. Encode each panel’s prompt.
3. Sample the panels in sequence.
4. Arrange the panels on a page.

Nodes · [StoryDiffusion\_Apply](docs-en/ports-01.md#node-4) · [StoryDiffusion\_CLIPTextEncode](docs-en/ports-01.md#node-5) · [StoryDiffusion\_KSampler](docs-en/ports-01.md#node-6) · [Comic\_Type](docs-en/ports-01.md#node-1)

![Turn a storyboard into comic panels (Chinese diagram)](docs-cn/art/workflow.svg)

![StoryDiffusion_Apply wiring diagram](docs-cn/art/node-004.svg)

</details>

<details>
<summary>Extract scene text</summary>

The parser reads two scenes marked with `#` and `[NC]` and omits character names with `keep_character_name` disabled.

Example node · [Pre\_Translate\_prompt](docs-en/ports-01.md#node-3)

![Extract scene text](docs-cn/art/node-003.svg)

</details>

<details>
<summary>Generate a four-panel sequence from text</summary>

![Generate a four-panel sequence from text](images/storytxt2img.png)

</details>

<details>
<summary>Compose a scene with two characters</summary>

![Compose a scene with two characters](images/msdiffusion_txt2img_2role1img.png)

</details>

## ComfyUI workflow

[Extract scene text · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/170-story-scene-text.json)

The preview should contain `blue-river`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-storydiffusion-offline@2.0.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `StoryDiffusion_KSampler`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
