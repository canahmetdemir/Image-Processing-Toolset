# Image Processing Toolset — Optical & Code Bench

An interactive computer vision workbench comparing **29+ classical image processing algorithms implemented from scratch in Python/NumPy** (`src/algorithms/models.py`) side-by-side against **OpenCV C++ kernels** (`src/opencv_ref/filters.py`) and **MATLAB reference scripts** (`src/matlab_ref/image_processing.m`), paired with an AST-powered **live source code inspector** and **Turkish / English (`TR` / `EN`)** bilingual UI.

> **Lightweight Single-Container Architecture:** Runs inside one stateless `python:3.11-slim` + `FastAPI` container (~74 MB idle RAM, zero X11/VNC or external database dependencies) designed for low-footprint VPS hosting behind Caddy.

---

## Quick Start (Docker)

```bash
docker compose up -d --build
```

Open **[http://localhost:8086](http://localhost:8086)** in your browser.

- Custom port override: `PORT=9086 docker compose up -d --build`
- Stop container: `docker compose down`

---

## Features

- **Optical Darkroom Interface (`TR` / `EN` Bilingual):** Neutral warm-graphite darkroom palette (`#111110` / `#171715`) prevents chromatic cast on grayscale and RGB specimens, featuring both a **Triptych** 3-pane view and an interactive **Split-Curtain** pixel wipe.
- **Live AST Source Code Inspector:** Inspects the exact function definition and original line numbers across `src/algorithms/models.py`, `src/algorithms/operations.py`, `src/opencv_ref/filters.py`, and `src/matlab_ref/image_processing.m` with calibrated syntax highlighting and `Function` / `Full file` line highlighting.
- **Spatial & Point Filters (29 Operations):** Luminance, thresholding, brightness/contrast, CDF histogram equalization, Gaussian/mean/median smoothing, Laplacian/Sobel/Prewitt edge gradients, unsharp masking, 2D correlation vs. convolution, bilinear zoom/rotation, and binary morphology.
- **4-Point Projective Homography:** Interactive corner handles (`1–4`) solving the 8×8 linear homography matrix `H`, comparing forward pixel mapping against OpenCV inverse bilinear warping (`plaka.png` preset included).
- **2D Cross-Correlation Template Search:** Compares raw sliding-window correlation surfaces against normalized cross-correlation (`cv2.TM_CCOEFF_NORMED`) bounding-box detections.

---

## Project Structure

```text
Image-Processing-Toolset/
├── Dockerfile                        # Single-container python:3.11-slim + FastAPI runtime
├── docker-compose.yml                # One-command local launch on port 8086
├── requirements.txt                  # Headless web & vision dependencies
├── assets/
│   └── samples/                      # Unified 16-image evaluation dataset (filters, templates, plaka.png)
├── src/
│   ├── algorithms/
│   │   ├── models.py                 # From-scratch pixel & matrix algorithm implementations
│   │   └── operations.py             # Parameter bindings & 8×8 homography linear solver
│   ├── desktop_gui/                  # Preserved classic PyQt5 desktop windows
│   │   ├── main.py
│   │   ├── perspective_window.py
│   │   └── template_search_window.py
│   ├── opencv_ref/
│   │   └── filters.py                # OpenCV reference implementations
│   └── matlab_ref/
│       └── image_processing.m        # MATLAB reference scripts
└── webapp/
    ├── app.py                        # Stateless FastAPI vision & AST source-extraction backend
    └── static/                       # Bilingual (TR/EN) optical darkroom frontend
```
