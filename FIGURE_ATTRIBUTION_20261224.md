# Figure attribution (2026-12-24)

New teaching figures for this repository. All five are **schematics / teaching diagrams** drawn by the Python scripts in `figures/verified_20261224/scripts/`. They are not experimental data and use no external images.

Guides: [English](figures/verified_20261224/README.md) | [中文](figures/verified_20261224/README.zh.md)

| Figure | Size (px) | Licence | Source / generating script | SHA-256 |
| --- | --- | --- | --- | --- |
| [fig01_roles_overview.png](figures/verified_20261224/fig01_roles_overview.png)<br>Owner, Primary, project owners, shared role pool, outside models | 2000 x 1200, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `983610e78f2653ad7bfb51eb82b51911096e2ccf1b32e15c40e026e84d881941` |
| [fig02_role_assignment_lifecycle.png](figures/verified_20261224/fig02_role_assignment_lifecycle.png)<br>A role bot is borrowed for one task and released | 2000 x 1120, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `89d096ae6defadfc936ffa0e2b4b7f2e8f2877583557197ca3b067caa642ea48` |
| [fig03_review_loop.png](figures/verified_20261224/fig03_review_loop.png)<br>Freeze, review, findings, decide, next revision; reviewer choice and stop rule | 2100 x 1180, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `83c25cb4282156f5a3e074921a58feba5ba74ff67652156f401082b1954aa3fb` |
| [fig04_outside_models_and_ask_model.png](figures/verified_20261224/fig04_outside_models_and_ask_model.png)<br>Four outsourcing recipes and ask_model.py safeguards | 2000 x 1240, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `5abf12fb47c265f31f560c4f0dc1717bd2e19640e2dbb24c3b09df45775f1c1c` |
| [fig05_example_end_to_end.png](figures/verified_20261224/fig05_example_end_to_end.png)<br>Example run: DeepSeek plans, Gemini reviews, Primary decides | 2100 x 1100, 300 DPI PNG | CC0 1.0 | [scripts/generate_figures.py](figures/verified_20261224/scripts/generate_figures.py) with [scripts/draw_helpers.py](figures/verified_20261224/scripts/draw_helpers.py) | `d4e27828c371999ce367525938d3e90ecebb08fe87a0e3e526aca6c76bd8675f` |

## Licence

The figures and the two drawing scripts in `figures/verified_20261224/` are released under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). Repository licence: MIT. No third-party images are included. Fonts used at render time (Noto Sans CJK, DejaVu Sans Mono) are not redistributed.

## Reproduce

```bash
cd figures/verified_20261224
python3 scripts/generate_figures.py
sha256sum *.png
```

Needs Python 3 and Pillow. The script refuses to overwrite existing files; pass another output folder as the first argument to render elsewhere, then compare checksums.

## 中文说明

本仓库新增的 5 张图都是教学示意图，由 `figures/verified_20261224/scripts/` 中的 Python 脚本绘制，不是实验数据，也没有使用外部图片。图和绘图脚本以 CC0 1.0 发布。上表列出每张图的尺寸、许可、生成脚本和 SHA-256。
