# PySplat

PySplat is a modern, Python-based rewrite and architectural evolution of the classic **SPLAT!** (Signal Propagation, Loss, And Terrain) RF coverage analysis tool.

## Features

- **Modern GUI**: Built with PySide6, featuring a fully responsive dark-themed interface via `qdarktheme`.
- **Interactive Mapping**: Integrates `Folium` and `QWebEngineView` to natively render Leaflet maps, transmitters, and coverage heatmaps directly within the application.
- **Real-Time Terrain Profiling**: Uses `pyqtgraph` for lightning-fast 2D plotting of terrain elevations, Line-of-Sight (LOS) paths, and Fresnel zones.
- **High-Performance Core Engine**:
  - The heavy mathematical C++ core algorithms of SPLAT! (including ITWOM 3.0, Fresnel calculations, and Great Circle paths) have been ported to Python.
  - Highly optimized using **Numba** Just-In-Time (`@njit`) compilation to retain bare-metal execution speeds across massive Numpy spatial arrays.
- **Modern GIS Data Integration**: 
  - Say goodbye to legacy SDF files. PySplat utilizes **Rasterio** to ingest modern, high-precision GeoTIFF elevation models (e.g., Copernicus GLO-30m, SRTM).
  - Dynamically fetches urban buildings and vegetation canopy layers (Clutter) using **OpenStreetMap (Overpass API)** for real-world obstacle awareness.

## Project Structure

```text
PySplat/
├── src/
│   ├── core/           # Propagation physics, ITWOM 3.0, math algorithms
│   ├── data/           # GeoTIFF Terrain mapping & OSM Clutter retrieval
│   ├── gui/            # PySide6 Application components
│   │   ├── views/      # QWebEngine maps and pyqtgraph 2D profiles
│   │   └── widgets/    # Custom parameter docks
│   └── utils/          # Exporters, heatmap GeoTIFF generators
├── resources/          # UI Assets
├── tests/              # Cross-validation tests (C++ vs Python)
└── main.py             # Application Entrypoint
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Gecesars/PySplat.git
   cd PySplat
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # Linux/MacOS
   source venv/bin/activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Simply run the main application file from your terminal:
```bash
python main.py
```

## Disclaimer & Credits

This project pays homage to the original SPLAT! engine developed by John A. Magliacane (KD2BD) and the ITM/Longley-Rice implementations. The mathematical translations found within the core modules aim to preserve the original integrity while operating under modern Python paradigms.
