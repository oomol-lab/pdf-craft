# Installation Guide

This guide is for users of the Python library. Start with the standard package unless you deliberately want OCR models to run on your own NVIDIA GPU.

## Choose an installation

For vendor OCR, install:

```bash
python -m pip install pdf-craft
```

Vendor OCR uses a remote service, so CUDA is not required locally. You will still need the provider URL, model name, and credentials in your Python configuration.

For local OCR on a CUDA-capable NVIDIA GPU, install the local extra instead:

```bash
python -m pip install "pdf-craft[local]"
```

The extra supplies the Python runtime for local models. It does not choose a PyTorch wheel for your platform. Install a CUDA-compatible PyTorch build that matches your Python version, driver, and operating system. If you are unsure, use vendor OCR.

## Requirements

- Python `>=3.11,<3.14`
- Poppler for PDF conversion, OCR extraction, and PDF patching. Patching renders
  source pages only to sample local erasure colors; it does not rasterize them into
  the output.
- Ghostscript for PDF patching. It compiles the source page into a visual-only
  layer, so the original text cannot be selected beneath translated text.
- Network and valid credentials for vendor OCR
- A CUDA-capable NVIDIA GPU, matching PyTorch, model storage, and adequate VRAM for local OCR

PySide6/Qt is installed as a Python dependency. PDF patching also needs suitable
local fonts. Vector inline-formula rendering uses an optional, locally configured MathJax backend.

Using a virtual environment is recommended:

```bash
python3.11 -m venv .venv
source .venv/bin/activate  # macOS / Linux
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pdf-craft
```

## Install Poppler

The default PDF reader uses `pdfinfo` and `pdftoppm` with local and vendor OCR.
Publication page labels use Poppler's GLib API; install `libpoppler-glib8` (or the
distribution's ABI-equivalent package) on Linux. macOS Homebrew Poppler supplies
it; Windows deployments must make the corresponding DLLs discoverable to Python.
Custom handlers provide their own business reads/renders; no automatic full-input
validation runs. See [optional input assertions](ERROR_HANDLING.md#optional-input-assertions).


```bash
# macOS
brew install poppler

# Debian / Ubuntu
sudo apt-get update && sudo apt-get install poppler-utils libpoppler-glib8
```

On Windows, install a Poppler binary distribution and add its `bin` directory to `PATH`. The built-in Poppler adapter is selected automatically; `PDFOptions.pdf_handler` is reserved for async custom handlers.

Check the installation with `pdfinfo -v`.

For direct native reads with a non-PATH installation, use
`pdf_pages_count(path, pdf_handler=DefaultPDFHandler(poppler_path=directory))`
(`DefaultPDFHandler` is imported from `pdf_craft.pdf`). The same directory is
used for reading; invalid directories still fail.

Keep the PDF backends current when upgrading an existing deployment. PDF Craft
requires pypdf 6.21.2 or later within the 6.x series. Poppler is installed
separately: updating the Python package does not update the system tools.

```bash
python -m pip install --upgrade pdf-craft
# macOS
brew update
brew upgrade poppler
# Debian / Ubuntu: update to the versions available in your distribution
sudo apt-get update
sudo apt-get install --only-upgrade poppler-utils libpoppler-glib8
```

Backend upgrades do not guarantee that a previously unsupported document becomes compatible.

## Install Ghostscript for PDF patching

PDF patching requires the Ghostscript command-line executable:

```bash
# macOS
brew install ghostscript

# Debian / Ubuntu
sudo apt-get update && sudo apt-get install ghostscript
```

On Windows, install Ghostscript and add `gswin64c.exe` to `PATH`. Confirm that
`gs --version` (or `gswin64c --version`) works in the same environment that
runs Python.

## Optional: vector inline formulas in patched PDFs

Install Node.js 24 and the following packages in a directory you control.
Point `PDF_CRAFT_MATHJAX_DIR` at that absolute directory (the parent of
`node_modules`) in the environment that runs pdf-craft.

```bash
npm install --prefix "$HOME/.local/share/pdf-craft-mathjax" --save-exact \
  @mathjax/src@4.1.3 pdfkit@0.21.0 svg-to-pdfkit@0.1.8
export PDF_CRAFT_MATHJAX_DIR="$HOME/.local/share/pdf-craft-mathjax"
```

On Windows, set the same environment variable in PowerShell using
`$env:PDF_CRAFT_MATHJAX_DIR = "C:\path\to\pdf-craft-mathjax"`.
Keep `node` on `PATH`. MathJax's npm dependencies include its formula font.

With the default `PatchTextOptions(render_inline_formulas=True)`, a configured
backend writes supported expressions as vector fragments. Missing dependencies,
unsupported syntax, and rendering failures fall back to readable plain text.
The Python package does not install the backend or download assets at render time.


## Local OCR setup

Run `nvidia-smi` to confirm that the NVIDIA driver and GPU are visible. Then use the [PyTorch installation selector](https://pytorch.org/get-started/locally/) to install an appropriate CUDA build. Confirm it with:

```bash
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available())"
```

Local OCR requires `True`. Models download on first use by default. To pre-download a model and later run without downloads:

```python
from pdf_craft import DeepSeekOCRLocalConfig, PDFCraft, PDFOptions

PDFCraft().predownload_models(ocr=DeepSeekOCRLocalConfig(models_cache_path="models"))
craft = PDFCraft(pdf=PDFOptions(ocr=DeepSeekOCRLocalConfig(
    models_cache_path="models", local_only=True,
)))
```

## Verify the package

```bash
python -c "import pdf_craft; print(pdf_craft.__file__)"
```

This verifies installation only; it does not download a model or call an OCR service. See the [OCR Backend Guide](OCR_BACKENDS.md) for runtime configuration and [Troubleshooting](TROUBLESHOOTING.md) for common setup failures.
