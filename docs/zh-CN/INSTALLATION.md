# 安装指南

这份指南面向使用 pdf-craft Python 库的用户。它只解决一个问题：根据你的设备条件，
把 pdf-craft 和处理 PDF 所需的系统依赖安装好。

## 先决定安装哪一种

大多数用户直接安装标准版本即可：

```bash
python -m pip install pdf-craft
```

标准版本包含 vendor OCR、Markdown/EPUB 渲染和 PDF 翻译所需的依赖。vendor OCR 使用
远程服务的计算资源，本机不需要 CUDA。DeepSeek OCR 和 DeepSeek OCR 2 的配置需要
`base_url`、`model` 和 `api_key`；百度 Unlimited OCR 的配置需要 `ak` 和 `sk`，
`base_url` 有默认值。

只有在你明确希望让 OCR 模型运行在自己的 NVIDIA GPU 上时，才安装 local extra：

```bash
python -m pip install "pdf-craft[local]"
```

local extra 提供本地 OCR 所需的 Hugging Face、Transformers 等运行时。它不会替你选择
适合所有设备的 PyTorch CUDA wheel；你仍需要根据操作系统、Python 版本、NVIDIA 驱动和
CUDA 环境安装匹配的 PyTorch。没有可用 CUDA 设备时，使用标准版本和 vendor OCR。

如果你不确定自己应该选哪一种，使用标准版本。

## 系统要求

- Python `>=3.11,<3.14`。
- Poppler：PDF 页面渲染、OCR 提取和 PDF 写回都需要它。写回会渲染源页以估计局部擦除颜色，
  但不会将该 raster 当作输出页面。
- Ghostscript：PDF 写回需要它将源页编译为纯视觉底图，避免原文在译文下方被选中。
- vendor OCR：网络连接和有效的供应商配置；只要运行 OCR 提取，还需要 Poppler；本机不需要 CUDA。
- local OCR：支持 CUDA 的 NVIDIA GPU、匹配的 PyTorch、模型缓存、足够的显存和 Poppler。

PySide6/Qt 会作为 Python 依赖安装；PDF 写回还需要本机有合适的字体。行内公式矢量渲染使用本地配置的可选 MathJax 后端。

local OCR 的显存需求取决于所选模型、`ocr_size` 和输入页面。不要把某个模型的显存
经验值当作所有 backend 的硬性要求；如果设备资源不足，优先使用 vendor OCR。

## 建议使用虚拟环境

虚拟环境可以避免 pdf-craft 与系统中其他 Python 项目互相影响。以 Python 3.11 为例：

```bash
python3.11 -m venv .venv
source .venv/bin/activate       # macOS / Linux
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install pdf-craft
```

如果要使用 local OCR，在安装标准版本的位置改为：

```bash
python -m pip install "pdf-craft[local]"
```

安装完成后，后续命令都应在这个虚拟环境中执行。

## 安装 Poppler

默认 PDF 读取器使用 `pdfinfo` 和 `pdftoppm`，适用于本地和供应商 OCR。出版页码标签
还需要 Poppler 的 GLib 库：Linux 安装 `libpoppler-glib8` 或对应 ABI 包；macOS 的
Homebrew Poppler 已包含它，Windows 需确保 Python 能找到相应 DLL。
自定义 handler 提供实际读取与渲染，不会额外执行整份输入门禁。
详见[可选输入断言](ERROR_HANDLING.md#可选输入断言)。


Poppler 提供 PDF 的只读信息、原生文本和页面渲染；出版页码标签使用其 GLib 公开 API。安装后，`pdfinfo` 应该能在
终端中直接执行。

### macOS

使用 Homebrew：

```bash
brew install poppler
```

### Debian / Ubuntu

```bash
sudo apt-get update
sudo apt-get install poppler-utils libpoppler-glib8
```

### Windows

下载适用于 Windows 的 Poppler 二进制包，将其中的 `bin` 目录加入系统 `PATH`，然后重新
打开终端。

### 验证 Poppler

```bash
pdfinfo -v
```

如果出现 `command not found` 或 Windows 找不到命令，请先修复 PATH，再运行 pdf-craft。

直接使用非 PATH 中的工具目录时，可以调用
`pdf_pages_count(path, pdf_handler=DefaultPDFHandler(poppler_path=directory))`
（`DefaultPDFHandler` 从 `pdf_craft.pdf` 导入）。读取使用该目录；无效目录仍报错。

升级已有部署时，也应更新 PDF 后端。PDF Craft 要求 pypdf 6.21.2 或更新的 6.x
版本。Poppler 是独立安装的系统工具，升级 Python 包不会自动升级它。

```bash
python -m pip install --upgrade pdf-craft
# macOS
brew update
brew upgrade poppler
# Debian / Ubuntu：升级到发行版仓库提供的版本
sudo apt-get update
sudo apt-get install --only-upgrade poppler-utils libpoppler-glib8
```

后端升级不保证此前不兼容的文件变得可处理。

## 为 PDF 写回安装 Ghostscript

PDF 写回需要 Ghostscript 命令行程序：

### macOS

```bash
brew install ghostscript
```

### Debian / Ubuntu

```bash
sudo apt-get update
sudo apt-get install ghostscript
```

### Windows

安装 Ghostscript 并将 `gswin64c.exe` 加入 `PATH`。在运行 Python 的同一环境中确认
`gs --version`（或 `gswin64c --version`）可用。

## 可选：PDF 行内公式矢量渲染

安装 Node.js 24，在自己管理的目录安装以下 npm 包。在运行 pdf-craft 的环境中，
将 `PDF_CRAFT_MATHJAX_DIR` 设为该目录的绝对路径（`node_modules` 的上一级）。

```bash
npm install --prefix "$HOME/.local/share/pdf-craft-mathjax" --save-exact \
  @mathjax/src@4.1.3 pdfkit@0.21.0 svg-to-pdfkit@0.1.8
export PDF_CRAFT_MATHJAX_DIR="$HOME/.local/share/pdf-craft-mathjax"
```

Windows PowerShell 可用 `$env:PDF_CRAFT_MATHJAX_DIR = "C:\path\to\pdf-craft-mathjax"`。
确保 `node` 在 `PATH` 中。MathJax 的 npm 依赖包含公式字体。

`PatchTextOptions(render_inline_formulas=True)` 默认开启。后端配置可用时，支持的公式会写成 PDF
矢量片段；缺少依赖、语法不受支持或渲染失败时，写回可读纯文本。Python 包不会安装后端，
转换时也不会下载资源。


## local OCR 的 CUDA 环境

只有选择 local OCR 时才需要这部分准备。vendor OCR 用户可以跳过。

### 1. 检查 NVIDIA 驱动和 GPU

```bash
nvidia-smi
```

如果命令不存在、没有显示 NVIDIA GPU，或驱动状态异常，当前设备无法运行 local OCR。

### 2. 安装匹配的 PyTorch

PyTorch 的安装命令取决于操作系统、Python 版本和 CUDA wheel。请在 PyTorch 官方安装
页面选择与你的环境匹配的命令，不要盲目复制其他机器的 CUDA 版本：

<https://pytorch.org/get-started/locally/>

pdf-craft 不直接固定 `torch` 或 `torchvision` 版本，原因是 CPU、CUDA 和不同平台需要
不同的 wheel。安装后可以检查 CUDA 是否可用：

```bash
python -c "import torch; print(torch.__version__); print('CUDA available:', torch.cuda.is_available())"
```

local OCR 需要输出 `CUDA available: True`。如果输出为 `False`，请使用 vendor OCR，
或先修复 PyTorch、驱动和 CUDA 环境，再继续配置 local OCR。

### 3. 安装 pdf-craft local extra

在确认 PyTorch CUDA 环境可用后安装：

```bash
python -m pip install "pdf-craft[local]"
```

该 extra 通过 `doc-page-extractor[local]` 提供本地 OCR 运行时。模型首次使用时可能会
从模型仓库下载较大的文件。你可以先下载模型并在之后完全离线运行：

```python
from pdf_craft import DeepSeekOCRLocalConfig, PDFCraft, PDFOptions

download_ocr = DeepSeekOCRLocalConfig(
    models_cache_path="models",
    enable_devices_numbers=[0],
)
PDFCraft().predownload_models(ocr=download_ocr)

offline_ocr = DeepSeekOCRLocalConfig(
    models_cache_path="models",
    local_only=True,
    enable_devices_numbers=[0],
)
craft = PDFCraft(pdf=PDFOptions(ocr=offline_ocr))
```

`models_cache_path` 指定模型缓存目录，`local_only=True` 禁止运行时下载模型，
`enable_devices_numbers` 指定可使用的 GPU 编号。预下载阶段可以暂时将 `local_only`
设为 `False` 或省略；模型下载完成后再用 `local_only=True` 运行。

三种 local 配置都支持这些参数。`DeepSeekOCR2LocalConfig` 的已验证 `ocr_size` 是
`base`，显式使用 `tiny` 会提前失败；`UnlimitedOCRLocalConfig` 只支持 `base` 和
`gundam`。

## 验证 Python 包安装

无论选择 vendor OCR 还是 local OCR，都可以先验证 Python 包是否能够导入：

```bash
python -c "import pdf_craft; print(pdf_craft.__file__)"
```

这一步只验证包安装，不会下载模型、调用 OCR 服务或处理 PDF。真正开始转换时，再按
README 的快速开始示例创建对应的 OCR 配置对象。

## 运行前的配置边界

- 库 API 不会自动读取 `.env`；请在 Python 代码中显式传入 OCR 配置和翻译 LLM 配置。
- DeepSeek vendor OCR 需要 `base_url`、`model`、`api_key` 和网络连接；Unlimited OCR
  vendor 需要 `ak`、`sk` 和网络连接，`base_url` 可省略。
- local OCR 需要本机 CUDA、PyTorch、模型文件和显存。
- OCR 只负责页面识别；翻译需要单独的文本 LLM 配置。

安装完成后即可按 README 的快速开始示例运行。运行 PDF 转换、PDF patch 或 PDF translation
时遇到 Poppler、CUDA、模型下载或远程请求错误，应先检查本指南对应的安装条件和配置字段。
