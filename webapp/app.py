import ast
import base64
import io
import json
import os
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import cv2
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parent.parent
ALGORITHMS_DIR = ROOT_DIR / "src" / "algorithms"
IMAGES_DIR = ROOT_DIR / "assets" / "samples"
STATIC_DIR = Path(__file__).resolve().parent / "static"

if str(ALGORITHMS_DIR) not in sys.path:
    sys.path.insert(0, str(ALGORITHMS_DIR))

from models import Models  # noqa: E402

PLOT_LOCK = threading.Lock()

app = FastAPI(
    title="Image Processing Toolset",
    description="Single-container comparative computer vision workbench (From-Scratch Python/NumPy vs OpenCV & MATLAB)",
    version="2.1.0",
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Mapping each operation ID to real function names / MATLAB headers across the repository
SOURCE_MAP: Dict[str, Dict[str, Optional[str]]] = {
    "grayscale": {"models": "convertBlackAndWhite", "opencv": "BlackandWhite", "matlab": "Siyah Beyaza Çevir"},
    "threshold": {"models": "esikleme", "opencv": "esikleme", "matlab": "Eşikleme"},
    "brightness": {"models": "parlaklikAyarlama", "opencv": "parlaklikAyarlama", "matlab": "Parlaklık Ayarlama"},
    "negative": {"models": "negativeImage", "opencv": "negativeImage", "matlab": "Negatif Resim"},
    "contrast": {"models": "kontrastAyarlama", "opencv": "kontrastAyarlama", "matlab": "Kontrast Ayarlama"},
    "contrast_stretch": {"models": "kontrastGerme", "opencv": None, "matlab": "Kontrast Germe"},
    "hist_eq": {"models": "histogramEsitleme", "opencv": "histogramEsitleme", "matlab": "Histogram Eşitleme"},
    "histogram": {"models": "histogram", "opencv": "histogram", "matlab": "Histogram"},
    "box_lowpass": {"models": "alcakGecirenFiltre", "opencv": "meanAlcakGecirenFiltre", "matlab": "Mean Alçak Geçiren Filtre"},
    "gaussian_lowpass": {"models": "gaussAlcakGecirenFiltre", "opencv": "gaussAlcakGecirenFiltre", "matlab": "Gauss Alçak Geçiren Filtre"},
    "mean_filter": {"models": "meanAlcakGecirenFiltre", "opencv": "meanAlcakGecirenFiltre", "matlab": "Mean Alçak Geçiren Filtre"},
    "median_filter": {"models": "medianAlcakGecirenFiltre", "opencv": "medianAlcakGecirenFiltre", "matlab": "Meadian Alçak Geçiren Filtre"},
    "laplacian": {"models": "laplasFiltre", "opencv": "laplasFiltre", "matlab": "Laplas Filtresi"},
    "sobel": {"models": "sobelFiltre", "opencv": "sobelFiltre", "matlab": "Sobel Filtresi"},
    "prewitt": {"models": "prewittFiltre", "opencv": "prewittFiltre", "matlab": "Prewitt Filtresi"},
    "unsharp_edge": {"models": "kenarGoruntusuIleResmiNetlestirme", "opencv": "kenarGoruntusuIleResmiNetlestirme", "matlab": "Kenar Görüntüsü ile resim netleştirme"},
    "conv_sharpen": {"models": "konvolusyonIleNetlestirme", "opencv": "konvolusyonIleNetlestirme", "matlab": "Konvolüsyon ile Resim Netleştirme"},
    "correlation": {"models": "korelasyon", "opencv": "korelasyon", "matlab": "Korelasyon"},
    "convolution": {"models": "konvolusyon", "opencv": "konvolusyon", "matlab": "Konvolüsyon"},
    "rotate": {"models": "aciliDondurme", "opencv": "aciliDondurme", "matlab": "Açılı Döndürme"},
    "flip_180": {"models": "goruntuTersCevirme", "opencv": "goruntuTersCevirme", "matlab": "Ters Çevir"},
    "mirror": {"models": "goruntuAynalama", "opencv": "goruntuAynalama", "matlab": "Aynala"},
    "translate": {"models": "goruntuOteleme", "opencv": "goruntuOteleme", "matlab": "Öteleme"},
    "zoom_in": {"models": "yakinlastirma", "opencv": "yakinlastirma", "matlab": "Yakınlaştırma"},
    "zoom_out": {"models": "uzaklastirma", "opencv": "uzaklastirma", "matlab": "Uzaklaştırma"},
    "dilation": {"models": "yayma", "opencv": "yayma", "matlab": "Yayma"},
    "erosion": {"models": "asindirma", "opencv": "asindirma", "matlab": "Aşındırma"},
    "opening": {"models": "acma", "opencv": "acma", "matlab": "Açma"},
    "closing": {"models": "kapama", "opencv": "kapama", "matlab": "Kapama"},
    "perspective": {"models": "perspektifDuzeltme", "operations": "perspektifDuzeltme", "opencv": None, "matlab": None},
    "search": {"models": "crossCorrelation", "opencv": None, "matlab": None},
}

OPERATIONS_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "grayscale",
        "category": "Point & intensity",
        "name": "Grayscale luminance",
        "tr_name": "Siyah Beyaz'a Çevir",
        "formula": "Y = 0.299R + 0.587G + 0.114B",
        "params": [],
    },
    {
        "id": "threshold",
        "category": "Point & intensity",
        "name": "Binary threshold",
        "tr_name": "Eşikleme",
        "formula": "g(x,y) = 255 if f(x,y) ≥ T else 0",
        "params": [
            {"key": "threshold", "label": "Threshold T", "type": "int", "min": 0, "max": 255, "step": 1, "default": 128}
        ],
    },
    {
        "id": "brightness",
        "category": "Point & intensity",
        "name": "Brightness gain",
        "tr_name": "Parlaklık Ayarı",
        "formula": "g(x,y) = clip(α · f(x,y), 0, 255)",
        "params": [
            {"key": "brightness", "label": "Gain α", "type": "float", "min": 0.2, "max": 3.0, "step": 0.1, "default": 1.35}
        ],
    },
    {
        "id": "negative",
        "category": "Point & intensity",
        "name": "Intensity inversion",
        "tr_name": "Negatif Görüntü",
        "formula": "g(x,y) = 255 - f(x,y)",
        "params": [],
    },
    {
        "id": "contrast",
        "category": "Point & intensity",
        "name": "Linear contrast & bias",
        "tr_name": "Kontrast Ayarlama",
        "formula": "g(x,y) = clip(a · f(x,y) + b, 0, 255)",
        "params": [
            {"key": "a", "label": "Slope a", "type": "float", "min": 0.2, "max": 3.0, "step": 0.1, "default": 1.4},
            {"key": "b", "label": "Bias b", "type": "float", "min": -100, "max": 100, "step": 5, "default": 15},
        ],
    },
    {
        "id": "contrast_stretch",
        "category": "Point & intensity",
        "name": "Min-max contrast stretch",
        "tr_name": "Kontrast Germe",
        "formula": "g = 255 · (f - f_min) / (f_max - f_min)",
        "params": [],
    },
    {
        "id": "hist_eq",
        "category": "Point & intensity",
        "name": "Histogram equalization",
        "tr_name": "Histogram Eşitleme",
        "formula": "h(v) = round((CDF(v) - CDF_min) / (N - CDF_min) · 255)",
        "params": [],
    },
    {
        "id": "histogram",
        "category": "Point & intensity",
        "name": "Intensity distribution plot",
        "tr_name": "Histogram Grafiği",
        "formula": "H(k) = count{(x,y) : I(x,y) = k}",
        "params": [],
    },
    {
        "id": "box_lowpass",
        "category": "Spatial smoothing",
        "name": "Box accumulation filter",
        "tr_name": "Alçak Geçiren Filtre",
        "formula": "g = f ⊛ 1_{k×k}",
        "params": [
            {"key": "kernel", "label": "Kernel k", "type": "int", "min": 3, "max": 7, "step": 2, "default": 3}
        ],
    },
    {
        "id": "gaussian_lowpass",
        "category": "Spatial smoothing",
        "name": "Gaussian low-pass (5×5)",
        "tr_name": "Gauss Alçak Geçiren Filtre",
        "formula": "G(x,y) = (1 / 2πσ²) exp(-(x²+y²)/2σ²)",
        "params": [
            {"key": "sigma", "label": "Sigma σ", "type": "float", "min": 0.5, "max": 5.0, "step": 0.25, "default": 1.5}
        ],
    },
    {
        "id": "mean_filter",
        "category": "Spatial smoothing",
        "name": "Mean neighborhood filter",
        "tr_name": "Ortalama Alçak Geçiren Filtre",
        "formula": "g(x,y) = (1/k²) ∑ f(x+i, y+j)",
        "params": [
            {"key": "kernel", "label": "Kernel k", "type": "int", "min": 3, "max": 9, "step": 2, "default": 5}
        ],
    },
    {
        "id": "median_filter",
        "category": "Spatial smoothing",
        "name": "Median rank filter",
        "tr_name": "Medyan Alçak Geçiren Filtre",
        "formula": "g(x,y) = median{f(x+i, y+j)}",
        "params": [
            {"key": "kernel", "label": "Kernel k", "type": "int", "min": 3, "max": 7, "step": 2, "default": 3}
        ],
    },
    {
        "id": "laplacian",
        "category": "Gradients & kernels",
        "name": "Laplacian 8-neighbor edge",
        "tr_name": "Laplas Filtresi",
        "formula": "∇²f = [[1,1,1],[1,-8,1],[1,1,1]]",
        "params": [],
    },
    {
        "id": "sobel",
        "category": "Gradients & kernels",
        "name": "Sobel gradient magnitude",
        "tr_name": "Sobel Filtresi",
        "formula": "|G| = √(Gx² + Gy²)",
        "params": [],
    },
    {
        "id": "prewitt",
        "category": "Gradients & kernels",
        "name": "Prewitt gradient magnitude",
        "tr_name": "Prewitt Filtresi",
        "formula": "|G| = √((f*Px)² + (f*Py)²)",
        "params": [],
    },
    {
        "id": "unsharp_edge",
        "category": "Gradients & kernels",
        "name": "Unsharp edge boost",
        "tr_name": "Kenar Görüntüsü ile Netleştirme",
        "formula": "f_sharp = f + k · (f - f_smooth)",
        "params": [
            {"key": "k", "label": "Amount k", "type": "float", "min": 0.2, "max": 1.5, "step": 0.1, "default": 0.6}
        ],
    },
    {
        "id": "conv_sharpen",
        "category": "Gradients & kernels",
        "name": "High-boost 3×3 sharpen",
        "tr_name": "Konvolüsyon ile Netleştirme",
        "formula": "K = [[0,-2,0],[-2,11,-2],[0,-2,0]] / 3",
        "params": [],
    },
    {
        "id": "correlation",
        "category": "Gradients & kernels",
        "name": "2D spatial correlation",
        "tr_name": "Korelasyon",
        "formula": "(f ⊗ h)(x,y) = ∑ f(x+i,y+j) h(i,j)",
        "params": [],
    },
    {
        "id": "convolution",
        "category": "Gradients & kernels",
        "name": "2D spatial convolution",
        "tr_name": "Konvolüsyon",
        "formula": "(f * h)(x,y) = ∑ flip(f) · h",
        "params": [],
    },
    {
        "id": "rotate",
        "category": "Geometry & resampling",
        "name": "Euclidean rotation",
        "tr_name": "Açılı Döndürme",
        "formula": "x' = x cosθ - y sinθ, y' = x sinθ + y cosθ",
        "params": [
            {"key": "angle", "label": "Angle (°)", "type": "float", "min": -180, "max": 180, "step": 5, "default": 30}
        ],
    },
    {
        "id": "flip_180",
        "category": "Geometry & resampling",
        "name": "180° axis inversion",
        "tr_name": "Görüntüyü Ters Çevir",
        "formula": "g(W-1-x, H-1-y) = f(x,y)",
        "params": [],
    },
    {
        "id": "mirror",
        "category": "Geometry & resampling",
        "name": "Horizontal reflection",
        "tr_name": "Görüntü Aynalama",
        "formula": "g(W-1-x, y) = f(x,y)",
        "params": [],
    },
    {
        "id": "translate",
        "category": "Geometry & resampling",
        "name": "Planar shift",
        "tr_name": "Görüntü Öteleme",
        "formula": "g(x + Δx, y + Δy) = f(x,y)",
        "params": [
            {"key": "dx", "label": "Offset Δx (px)", "type": "int", "min": -200, "max": 200, "step": 10, "default": 45},
            {"key": "dy", "label": "Offset Δy (px)", "type": "int", "min": -200, "max": 200, "step": 10, "default": 30},
        ],
    },
    {
        "id": "zoom_in",
        "category": "Geometry & resampling",
        "name": "Bilinear magnification",
        "tr_name": "Yakınlaştır (Bilinear)",
        "formula": "Bilinear 4-neighbor interpolation (s > 1)",
        "params": [
            {"key": "zoom", "label": "Scale s", "type": "float", "min": 1.2, "max": 2.4, "step": 0.2, "default": 1.6}
        ],
    },
    {
        "id": "zoom_out",
        "category": "Geometry & resampling",
        "name": "Bilinear decimation",
        "tr_name": "Uzaklaştır (Bilinear)",
        "formula": "Bilinear subsampling (1 / s)",
        "params": [
            {"key": "zoom", "label": "Divisor s", "type": "float", "min": 1.2, "max": 4.0, "step": 0.2, "default": 2.0}
        ],
    },
    {
        "id": "dilation",
        "category": "Binary morphology",
        "name": "Morphological dilation",
        "tr_name": "Yayma",
        "formula": "A ⊕ B = {z : (B̂)_z ∩ A ≠ ∅}",
        "params": [],
    },
    {
        "id": "erosion",
        "category": "Binary morphology",
        "name": "Morphological erosion",
        "tr_name": "Aşındırma",
        "formula": "A ⊖ B = {z : (B)_z ⊆ A}",
        "params": [],
    },
    {
        "id": "opening",
        "category": "Binary morphology",
        "name": "Morphological opening",
        "tr_name": "Açma (Aşındırma → Yayma)",
        "formula": "A ∘ B = (A ⊖ B) ⊕ B",
        "params": [],
    },
    {
        "id": "closing",
        "category": "Binary morphology",
        "name": "Morphological closing",
        "tr_name": "Kapama (Yayma → Aşındırma)",
        "formula": "A • B = (A ⊕ B) ⊖ B",
        "params": [],
    },
]


def _extract_python_func(rel_path: str, func_name: str) -> Optional[Dict[str, Any]]:
    file_path = ROOT_DIR / rel_path
    if not file_path.is_file():
        return None
    source_text = file_path.read_text(encoding="utf-8")
    lines = source_text.splitlines()
    tree = ast.parse(source_text)

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == func_name:
            start = node.lineno
            end = getattr(node, "end_lineno", start)
            raw_slice = lines[start - 1 : end]
            # Dedent class methods cleanly while preserving relative indentation
            non_empty = [ln for ln in raw_slice if ln.strip()]
            indent = min((len(ln) - len(ln.lstrip()) for ln in non_empty), default=0)
            snippet = "\n".join(ln[indent:] if len(ln) >= indent else ln for ln in raw_slice)
            return {
                "file": rel_path,
                "language": "python",
                "symbol": func_name,
                "start_line": start,
                "end_line": end,
                "snippet": snippet,
                "full_file": source_text,
            }
    return None


def _extract_matlab_block(header_prefix: str) -> Optional[Dict[str, Any]]:
    rel_path = "src/matlab_ref/image_processing.m"
    file_path = ROOT_DIR / rel_path
    if not file_path.is_file():
        return None
    source_text = file_path.read_text(encoding="utf-8")
    lines = source_text.splitlines()

    start_idx = None
    for idx, line in enumerate(lines):
        cleaned = line.lstrip("%").strip()
        if cleaned.lower() == header_prefix.lower():
            start_idx = idx
            break

    if start_idx is None:
        return None

    end_idx = start_idx
    while end_idx + 1 < len(lines) and lines[end_idx + 1].strip() != "":
        end_idx += 1

    block_lines = []
    for idx, ln in enumerate(lines[start_idx : end_idx + 1]):
        if idx == 0:
            block_lines.append(ln)
        else:
            # Uncomment code lines in goruntuIsleme.m so MATLAB syntax tokens highlight properly
            if ln.startswith("% "):
                block_lines.append(ln[2:])
            elif ln.startswith("%"):
                block_lines.append(ln[1:])
            else:
                block_lines.append(ln)

    return {
        "file": rel_path,
        "language": "matlab",
        "symbol": header_prefix,
        "start_line": start_idx + 1,
        "end_line": end_idx + 1,
        "snippet": "\n".join(block_lines),
        "full_file": source_text,
    }


def _pil_to_data_url(img: Image.Image) -> str:
    buf = io.BytesIO()
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def _cv_to_pil(arr: np.ndarray) -> Image.Image:
    if arr.ndim == 2:
        return Image.fromarray(arr.astype(np.uint8), mode="L")
    rgb = cv2.cvtColor(arr.astype(np.uint8), cv2.COLOR_BGR2RGB)
    return Image.fromarray(rgb, mode="RGB")


async def _load_input_image(
    sample_name: Optional[str],
    upload: Optional[UploadFile],
    max_dim: int = 512,
) -> Tuple[Image.Image, Tuple[int, int]]:
    if upload is not None and upload.filename:
        raw = await upload.read()
        if not raw:
            raise HTTPException(status_code=400, detail="Uploaded image file is empty. Select a valid PNG or JPEG image.")
        img = Image.open(io.BytesIO(raw)).convert("RGB")
    elif sample_name:
        safe_name = os.path.basename(sample_name)
        target = IMAGES_DIR / safe_name
        if not target.is_file():
            raise HTTPException(status_code=404, detail=f"Sample image '{safe_name}' was not found in Algoritma/images.")
        img = Image.open(target).convert("RGB")
    else:
        raise HTTPException(status_code=400, detail="Select a sample specimen or upload an image file.")

    orig_size = img.size
    if max_dim and max(img.size) > max_dim:
        scale = max_dim / float(max(img.size))
        new_size = (max(1, int(round(img.width * scale))), max(1, int(round(img.height * scale))))
        img = img.resize(new_size, Image.Resampling.LANCZOS)

    return img, orig_size


def _render_darkroom_histogram(values: np.ndarray, title: str, accent: str) -> Image.Image:
    with PLOT_LOCK:
        fig, ax = plt.subplots(figsize=(6.2, 4.2), dpi=135)
        fig.patch.set_facecolor("#141413")
        ax.set_facecolor("#141413")
        ax.fill_between(range(256), values, color=accent, alpha=0.28)
        ax.plot(range(256), values, color=accent, linewidth=1.35)
        ax.set_xlim(0, 255)
        ax.set_title(title, color="#ECECE8", fontsize=10.5, pad=10)
        ax.set_xlabel("Luminance bin (0–255)", color="#989890", fontsize=8.5)
        ax.set_ylabel("Pixel count", color="#989890", fontsize=8.5)
        ax.tick_params(colors="#989890", labelsize=8)
        ax.grid(color="#262623", linestyle="-", linewidth=0.6, axis="y")
        for spine in ax.spines.values():
            spine.set_color("#2C2C29")
        buf = io.BytesIO()
        fig.savefig(buf, format="png", bbox_inches="tight", facecolor=fig.get_facecolor())
        plt.close(fig)
        buf.seek(0)
        return Image.open(buf).convert("RGB")


def _run_algorithm_model(img_path: str, op_id: str, p: Dict[str, Any]) -> Image.Image:
    if op_id == "grayscale":
        return Models.convertBlackAndWhite(img_path)
    if op_id == "threshold":
        return Models.esikleme(img_path, int(p.get("threshold", 128)))
    if op_id == "brightness":
        return Models.parlaklikAyarlama(img_path, float(p.get("brightness", 1.35)))
    if op_id == "negative":
        return Models.negativeImage(img_path)
    if op_id == "contrast":
        return Models.kontrastAyarlama(img_path, float(p.get("a", 1.4)), float(p.get("b", 15)))
    if op_id == "contrast_stretch":
        return Models.kontrastGerme(img_path)
    if op_id == "hist_eq":
        return Models.histogramEsitleme(img_path)
    if op_id == "histogram":
        image = Image.open(img_path).convert("RGB")
        w, h = image.size
        hist = [0] * 256
        for x in range(w):
            for y in range(h):
                r, g, b = image.getpixel((x, y))
                hist[int((r + g + b) / 3)] += 1
        return _render_darkroom_histogram(np.array(hist), "From-scratch pixel loop histogram", "#E5A93C")
    if op_id == "box_lowpass":
        k = max(1, int(p.get("kernel", 3)))
        return Models.alcakGecirenFiltre(img_path, k)
    if op_id == "gaussian_lowpass":
        return Models.gaussAlcakGecirenFiltre(img_path, max(0.1, float(p.get("sigma", 1.5))))
    if op_id == "mean_filter":
        k = max(1, int(p.get("kernel", 5)))
        if k % 2 == 0:
            k += 1
        return Models.meanAlcakGecirenFiltre(img_path, k)
    if op_id == "median_filter":
        k = max(1, int(p.get("kernel", 3)))
        if k % 2 == 0:
            k += 1
        return Models.medianAlcakGecirenFiltre(img_path, k)
    if op_id == "laplacian":
        return Models.laplasFiltre(img_path)
    if op_id == "sobel":
        return Models.sobelFiltre(img_path)
    if op_id == "prewitt":
        return Models.prewittFiltre(img_path)
    if op_id == "unsharp_edge":
        return Models.kenarGoruntusuIleResmiNetlestirme(img_path, float(p.get("k", 0.6)))
    if op_id == "conv_sharpen":
        return Models.konvolusyonIleNetlestirme(img_path)
    if op_id == "correlation":
        return Models.korelasyon(img_path)
    if op_id == "convolution":
        return Models.konvolusyon(img_path)
    if op_id == "rotate":
        return Models.aciliDondurme(img_path, float(p.get("angle", 30)))
    if op_id == "flip_180":
        return Models.goruntuTersCevirme(img_path)
    if op_id == "mirror":
        return Models.goruntuAynalama(img_path)
    if op_id == "translate":
        return Models.goruntuOteleme(img_path, int(p.get("dx", 45)), int(p.get("dy", 30)))
    if op_id == "zoom_in":
        return Models.yakinlastirma(img_path, max(1.1, min(2.5, float(p.get("zoom", 1.6)))))
    if op_id == "zoom_out":
        return Models.uzaklastirma(img_path, max(1.1, float(p.get("zoom", 2.0))))
    if op_id == "dilation":
        return Models.yayma(img_path)
    if op_id == "erosion":
        return Models.asindirma(img_path)
    if op_id == "opening":
        return Models.acma(img_path)
    if op_id == "closing":
        return Models.kapama(img_path)
    raise HTTPException(status_code=400, detail=f"Unknown operation '{op_id}'.")


def _run_opencv_model(img_path: str, op_id: str, p: Dict[str, Any]) -> Image.Image:
    bgr = cv2.imread(img_path, cv2.IMREAD_COLOR)
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)

    if op_id == "grayscale":
        return _cv_to_pil(gray)
    if op_id == "threshold":
        t = int(p.get("threshold", 128))
        _, out = cv2.threshold(gray, t, 255, cv2.THRESH_BINARY)
        return _cv_to_pil(out)
    if op_id == "brightness":
        alpha = float(p.get("brightness", 1.35))
        out = np.clip(bgr.astype(np.float32) * alpha, 0, 255).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "negative":
        return _cv_to_pil(255 - gray)
    if op_id == "contrast":
        a = float(p.get("a", 1.4))
        b = float(p.get("b", 15))
        out = np.clip(gray.astype(np.float32) * a + b, 0, 255).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "contrast_stretch":
        mn, mx = float(gray.min()), float(gray.max())
        if mx - mn < 1e-6:
            return _cv_to_pil(gray)
        out = ((gray.astype(np.float32) - mn) * 255.0 / (mx - mn)).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "hist_eq":
        return _cv_to_pil(cv2.equalizeHist(gray))
    if op_id == "histogram":
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256]).flatten()
        return _render_darkroom_histogram(hist, "OpenCV calcHist distribution", "#7AA89F")
    if op_id == "box_lowpass":
        k = max(1, int(p.get("kernel", 3)))
        kernel = np.ones((k, k), dtype=np.float32)
        out = np.clip(cv2.filter2D(gray.astype(np.float32), -1, kernel), 0, 255).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "gaussian_lowpass":
        sigma = max(0.1, float(p.get("sigma", 1.5)))
        return _cv_to_pil(cv2.GaussianBlur(gray, (5, 5), sigmaX=sigma, sigmaY=sigma))
    if op_id == "mean_filter":
        k = max(1, int(p.get("kernel", 5)))
        if k % 2 == 0:
            k += 1
        return _cv_to_pil(cv2.blur(bgr, (k, k)))
    if op_id == "median_filter":
        k = max(3, int(p.get("kernel", 3)))
        if k % 2 == 0:
            k += 1
        return _cv_to_pil(cv2.medianBlur(gray, k))
    if op_id == "laplacian":
        kernel = np.array([[1, 1, 1], [1, -8, 1], [1, 1, 1]], dtype=np.float32)
        out = np.clip(cv2.filter2D(gray.astype(np.float32), -1, kernel), 0, 255).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "sobel":
        sx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
        sy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
        mag = np.clip(cv2.magnitude(sx, sy), 0, 255).astype(np.uint8)
        return _cv_to_pil(mag)
    if op_id == "prewitt":
        px = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]], dtype=np.float32)
        py = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]], dtype=np.float32)
        gx = cv2.filter2D(gray.astype(np.float32), -1, px)
        gy = cv2.filter2D(gray.astype(np.float32), -1, py)
        mag = np.clip(np.sqrt(gx ** 2 + gy ** 2), 0, 255).astype(np.uint8)
        return _cv_to_pil(mag)
    if op_id == "unsharp_edge":
        k = float(p.get("k", 0.6))
        smooth = cv2.blur(bgr, (9, 9))
        edge = np.clip((bgr.astype(np.float32) - smooth.astype(np.float32)) * k, 0, 255)
        sharp = np.clip(bgr.astype(np.float32) + edge, 0, 255).astype(np.uint8)
        return _cv_to_pil(sharp)
    if op_id == "conv_sharpen":
        kernel = np.array([[0, -2, 0], [-2, 11, -2], [0, -2, 0]], dtype=np.float32) / 3.0
        out = np.clip(cv2.filter2D(bgr.astype(np.float32), -1, kernel), 0, 255).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "correlation":
        kernel = np.array([[-1, -1, -1], [-2, 10, -2], [-1, -1, -1]], dtype=np.float32)
        out = np.clip(cv2.filter2D(gray.astype(np.float32), -1, kernel), 0, 255).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "convolution":
        kernel = cv2.flip(np.array([[-1, -1, -1], [-2, 10, -2], [-1, -1, -1]], dtype=np.float32), -1)
        out = np.clip(cv2.filter2D(gray.astype(np.float32), -1, kernel), 0, 255).astype(np.uint8)
        return _cv_to_pil(out)
    if op_id == "rotate":
        angle = float(p.get("angle", 30))
        h, w = bgr.shape[:2]
        rad = np.radians(angle)
        nw = int(np.ceil(w * abs(np.cos(rad)) + h * abs(np.sin(rad))))
        nh = int(np.ceil(w * abs(np.sin(rad)) + h * abs(np.cos(rad))))
        mat = cv2.getRotationMatrix2D((w / 2.0, h / 2.0), -angle, 1.0)
        mat[0, 2] += (nw - w) / 2.0
        mat[1, 2] += (nh - h) / 2.0
        out = cv2.warpAffine(bgr, mat, (nw, nh), borderValue=(255, 255, 255))
        return _cv_to_pil(out)
    if op_id == "flip_180":
        return _cv_to_pil(cv2.flip(bgr, -1))
    if op_id == "mirror":
        return _cv_to_pil(cv2.flip(bgr, 1))
    if op_id == "translate":
        dx, dy = int(p.get("dx", 45)), int(p.get("dy", 30))
        mat = np.float32([[1, 0, dx], [0, 1, dy]])
        return _cv_to_pil(cv2.warpAffine(bgr, mat, (bgr.shape[1], bgr.shape[0])))
    if op_id == "zoom_in":
        z = max(1.1, min(2.5, float(p.get("zoom", 1.6))))
        return _cv_to_pil(cv2.resize(gray, None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR))
    if op_id == "zoom_out":
        z = max(1.1, float(p.get("zoom", 2.0)))
        return _cv_to_pil(cv2.resize(gray, None, fx=1.0 / z, fy=1.0 / z, interpolation=cv2.INTER_LINEAR))
    if op_id in ("dilation", "erosion", "opening", "closing"):
        _, binary = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY)
        kernel = np.ones((3, 3), np.uint8)
        if op_id == "dilation":
            return _cv_to_pil(cv2.dilate(binary, kernel, iterations=1))
        if op_id == "erosion":
            return _cv_to_pil(cv2.erode(binary, kernel, iterations=1))
        if op_id == "opening":
            return _cv_to_pil(cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel))
        return _cv_to_pil(cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel))

    raise HTTPException(status_code=400, detail=f"Unknown operation '{op_id}'.")


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    html_path = STATIC_DIR / "index.html"
    return HTMLResponse(html_path.read_text(encoding="utf-8"))


@app.get("/api/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/api/operations")
def list_operations() -> Dict[str, Any]:
    return {"operations": OPERATIONS_CATALOG}


@app.get("/api/source/{target_id}")
def get_operation_source(target_id: str) -> Dict[str, Any]:
    mapping = SOURCE_MAP.get(target_id)
    if not mapping:
        raise HTTPException(status_code=404, detail=f"No source mapping for '{target_id}'.")

    tabs: List[Dict[str, Any]] = []

    if mapping.get("models"):
        item = _extract_python_func("src/algorithms/models.py", mapping["models"])  # type: ignore[arg-type]
        if item:
            item["id"] = "models"
            item["title"] = "src/algorithms/models.py"
            item["role"] = "From-scratch Python"
            item["tr_role"] = "Sıfırdan Python"
            tabs.append(item)

    if mapping.get("operations"):
        item = _extract_python_func("src/algorithms/operations.py", mapping["operations"])  # type: ignore[arg-type]
        if item:
            item["id"] = "operations"
            item["title"] = "src/algorithms/operations.py"
            item["role"] = "8×8 Linear Solver"
            item["tr_role"] = "8×8 Doğrusal Çözücü"
            tabs.append(item)

    if mapping.get("opencv"):
        item = _extract_python_func("src/opencv_ref/filters.py", mapping["opencv"])  # type: ignore[arg-type]
        if item:
            item["id"] = "opencv"
            item["title"] = "src/opencv_ref/filters.py"
            item["role"] = "OpenCV Reference"
            item["tr_role"] = "OpenCV Referans"
            tabs.append(item)
    elif target_id in ("perspective", "search"):
        # Provide the OpenCV C++ equivalent executed by the benchmark engine
        if target_id == "perspective":
            snippet = (
                "def warp_perspective_opencv(bgr, src_pts, dst_pts):\n"
                "    # Solves 3x3 homography and applies inverse bilinear interpolation\n"
                "    M = cv2.getPerspectiveTransform(\n"
                "        src_pts.astype(np.float32),\n"
                "        dst_pts.astype(np.float32),\n"
                "    )\n"
                "    h, w = bgr.shape[:2]\n"
                "    return cv2.warpPerspective(bgr, M, (w, h))"
            )
        else:
            snippet = (
                "def match_template_ncc(scene_gray, template_gray, threshold=0.75):\n"
                "    # Fast FFT/spatial normalized cross-correlation in C++\n"
                "    ncc = cv2.matchTemplate(scene_gray, template_gray, cv2.TM_CCOEFF_NORMED)\n"
                "    ys, xs = np.where(ncc >= threshold)\n"
                "    return ncc, list(zip(xs, ys))"
            )
        tabs.append(
            {
                "id": "opencv",
                "title": "webapp/app.py (cv2)",
                "role": "OpenCV C++ Kernel",
                "tr_role": "OpenCV C++ Çekirdeği",
                "file": "webapp/app.py",
                "language": "python",
                "symbol": "cv2",
                "start_line": 1,
                "end_line": len(snippet.splitlines()),
                "snippet": snippet,
                "full_file": snippet,
            }
        )

    if mapping.get("matlab"):
        m_item = _extract_matlab_block(mapping["matlab"])  # type: ignore[arg-type]
        if m_item:
            m_item["id"] = "matlab"
            m_item["title"] = "src/matlab_ref/image_processing.m"
            m_item["role"] = "MATLAB Script"
            m_item["tr_role"] = "MATLAB Betiği"
            tabs.append(m_item)

    return {"target_id": target_id, "tabs": tabs}


@app.get("/api/samples")
def list_samples() -> Dict[str, Any]:
    items = []
    if IMAGES_DIR.is_dir():
        for p in sorted(IMAGES_DIR.iterdir()):
            if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".bmp", ".gif"):
                with Image.open(p) as im:
                    w, h = im.size
                items.append(
                    {
                        "name": p.name,
                        "url": f"/api/samples/{p.name}",
                        "width": w,
                        "height": h,
                    }
                )
    return {"samples": items}


@app.get("/api/samples/{filename}")
def get_sample(filename: str) -> FileResponse:
    safe_name = os.path.basename(filename)
    target = IMAGES_DIR / safe_name
    if not target.is_file():
        raise HTTPException(status_code=404, detail="Sample not found")
    return FileResponse(str(target))


@app.post("/api/process")
async def process_image(
    operation: str = Form(...),
    engine: str = Form("both"),
    params: str = Form("{}"),
    max_dim: int = Form(512),
    sample_name: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
) -> Dict[str, Any]:
    try:
        parsed_params = json.loads(params) if params else {}
    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=400, detail=f"Invalid parameter payload: {exc}") from exc

    max_dim = max(128, min(1024, int(max_dim)))
    img, orig_size = await _load_input_image(sample_name, file, max_dim=max_dim)

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        tmp_path = tmp.name
        img.save(tmp_path, format="PNG")

    try:
        results: Dict[str, Any] = {
            "input": {
                "image": _pil_to_data_url(img),
                "width": img.width,
                "height": img.height,
                "original_width": orig_size[0],
                "original_height": orig_size[1],
            }
        }

        if engine in ("algorithm", "both"):
            t0 = time.perf_counter()
            alg_img = _run_algorithm_model(tmp_path, operation, parsed_params)
            alg_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            results["algorithm"] = {
                "image": _pil_to_data_url(alg_img),
                "width": alg_img.width,
                "height": alg_img.height,
                "elapsed_ms": alg_ms,
                "label": "Algoritma/models.py",
            }

        if engine in ("opencv", "both"):
            t0 = time.perf_counter()
            cv_img = _run_opencv_model(tmp_path, operation, parsed_params)
            cv_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            results["opencv"] = {
                "image": _pil_to_data_url(cv_img),
                "width": cv_img.width,
                "height": cv_img.height,
                "elapsed_ms": cv_ms,
                "label": "opencv/filtreler.py",
            }

        return results
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


@app.post("/api/perspective")
async def perspective_rectify(
    src_points: str = Form(...),
    dst_points: str = Form(...),
    engine: str = Form("both"),
    sample_name: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
) -> Dict[str, Any]:
    src = np.array(json.loads(src_points), dtype=np.float64)
    dst = np.array(json.loads(dst_points), dtype=np.float64)
    if src.shape != (4, 2) or dst.shape != (4, 2):
        raise HTTPException(status_code=400, detail="Provide four 2D source corners and four target corners.")

    img, orig_size = await _load_input_image(sample_name, file, max_dim=800)

    rows = []
    rhs = []
    for (x, y), (X, Y) in zip(src, dst):
        rows.append([x, y, 1, 0, 0, 0, -x * X, -y * X])
        rows.append([0, 0, 0, x, y, 1, -x * Y, -y * Y])
        rhs.extend([X, Y])
    A = np.array(rows, dtype=np.float64)
    b_vec = np.array(rhs, dtype=np.float64)
    try:
        coeffs = np.linalg.solve(A, b_vec)
    except np.linalg.LinAlgError as exc:
        raise HTTPException(status_code=400, detail="Corner points are collinear. Drag the four handles to form a valid quadrilateral.") from exc

    a00, a01, a02, a10, a11, a12, a20, a21 = [float(v) for v in coeffs]
    homography = [[a00, a01, a02], [a10, a11, a12], [a20, a21, 1.0]]

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        tmp_path = tmp.name
        img.save(tmp_path, format="PNG")

    try:
        response: Dict[str, Any] = {
            "homography": [[round(v, 5) for v in row] for row in homography],
            "input": {"width": img.width, "height": img.height, "original_width": orig_size[0], "original_height": orig_size[1]},
        }

        if engine in ("algorithm", "both"):
            t0 = time.perf_counter()
            alg_out = Models.perspektifDuzeltme(tmp_path, a00, a01, a02, a10, a11, a12, a20, a21, 1.0)
            alg_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            response["algorithm"] = {
                "image": _pil_to_data_url(alg_out),
                "elapsed_ms": alg_ms,
                "label": "Forward pixel mapping (models.py)",
            }

        if engine in ("opencv", "both"):
            t0 = time.perf_counter()
            bgr = cv2.imread(tmp_path, cv2.IMREAD_COLOR)
            M = cv2.getPerspectiveTransform(src.astype(np.float32), dst.astype(np.float32))
            warped = cv2.warpPerspective(bgr, M, (img.width, img.height))
            cv_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            response["opencv"] = {
                "image": _pil_to_data_url(_cv_to_pil(warped)),
                "elapsed_ms": cv_ms,
                "label": "Inverse bilinear warp (cv2)",
            }

        return response
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def _render_heatmap(matrix: np.ndarray, threshold: float, title: str) -> Image.Image:
    denom = float(matrix.max() - matrix.min())
    norm = (matrix - matrix.min()) / denom if denom > 1e-9 else np.zeros_like(matrix)
    highlighted = norm.copy()
    highlighted[highlighted < threshold] = 0.0

    with PLOT_LOCK:
        fig, ax = plt.subplots(figsize=(6.4, 4.4), dpi=135)
        fig.patch.set_facecolor("#141413")
        ax.set_facecolor("#141413")
        im = ax.imshow(highlighted, cmap="inferno", interpolation="nearest", vmin=0.0, vmax=1.0)
        cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cbar.ax.yaxis.set_tick_params(color="#989890", labelcolor="#989890", labelsize=8)
        ax.set_title(title, color="#ECECE8", fontsize=10.5, pad=10)
        ax.tick_params(colors="#989890", labelsize=8)
        for spine in ax.spines.values():
            spine.set_color("#2C2C29")
        buf = io.BytesIO()
        fig.savefig(buf, format="png", bbox_inches="tight", facecolor=fig.get_facecolor())
        plt.close(fig)
        buf.seek(0)
        return Image.open(buf).convert("RGB")


@app.post("/api/search")
async def visual_search(
    threshold: float = Form(0.75),
    sample_scene: Optional[str] = Form(None),
    sample_template: Optional[str] = Form(None),
    scene_file: Optional[UploadFile] = File(None),
    template_file: Optional[UploadFile] = File(None),
) -> Dict[str, Any]:
    scene_img, _ = await _load_input_image(sample_scene, scene_file, max_dim=800)
    tpl_img, _ = await _load_input_image(sample_template, template_file, max_dim=400)

    if tpl_img.width >= scene_img.width or tpl_img.height >= scene_img.height:
        raise HTTPException(status_code=400, detail="Template patch must have smaller dimensions than the scene image.")

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as s_tmp, tempfile.NamedTemporaryFile(
        suffix=".png", delete=False
    ) as t_tmp:
        s_path, t_path = s_tmp.name, t_tmp.name
        scene_img.save(s_path, format="PNG")
        tpl_img.save(t_path, format="PNG")

    try:
        t0 = time.perf_counter()
        raw_corr = Models.crossCorrelation(s_path, t_path)
        alg_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        alg_heatmap = _render_heatmap(raw_corr, float(threshold), "2D cross-correlation response (models.py)")

        t1 = time.perf_counter()
        scene_bgr = cv2.imread(s_path, cv2.IMREAD_COLOR)
        scene_gray = cv2.cvtColor(scene_bgr, cv2.COLOR_BGR2GRAY)
        tpl_gray = cv2.imread(t_path, cv2.IMREAD_GRAYSCALE)
        ncc = cv2.matchTemplate(scene_gray, tpl_gray, cv2.TM_CCOEFF_NORMED)
        peak_score = float(ncc.max())

        ys, xs = np.where(ncc >= float(threshold))
        boxes: List[Tuple[int, int, float]] = []
        th, tw = tpl_gray.shape[:2]
        order = np.argsort(ncc[ys, xs])[::-1]
        for idx in order:
            x, y = int(xs[idx]), int(ys[idx])
            score = float(ncc[y, x])
            if all(abs(x - bx) > tw // 2 or abs(y - by) > th // 2 for bx, by, _ in boxes):
                boxes.append((x, y, score))
            if len(boxes) >= 25:
                break

        annotated = scene_bgr.copy()
        # BGR equivalents of warm amber (#E5A93C -> 60, 169, 229)
        for x, y, sc in boxes:
            cv2.rectangle(annotated, (x, y), (x + tw, y + th), (60, 169, 229), 2)
            cv2.putText(
                annotated,
                f"{sc:.2f}",
                (x, max(14, y - 5)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (60, 169, 229),
                1,
                cv2.LINE_AA,
            )
        cv_ms = round((time.perf_counter() - t1) * 1000.0, 2)

        return {
            "scene": {"image": _pil_to_data_url(scene_img), "width": scene_img.width, "height": scene_img.height},
            "template": {"image": _pil_to_data_url(tpl_img), "width": tpl_img.width, "height": tpl_img.height},
            "algorithm_heatmap": {
                "image": _pil_to_data_url(alg_heatmap),
                "elapsed_ms": alg_ms,
                "label": "Algoritma/models.py",
            },
            "opencv_detection": {
                "image": _pil_to_data_url(_cv_to_pil(annotated)),
                "elapsed_ms": cv_ms,
                "matches_found": len(boxes),
                "peak_score": round(peak_score, 4),
                "label": "cv2.TM_CCOEFF_NORMED",
            },
        }
    finally:
        for p in (s_path, t_path):
            if os.path.exists(p):
                os.remove(p)
