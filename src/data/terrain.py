import os
import glob
import rasterio
from rasterio.merge import merge
from rasterio.vrt import WarpedVRT
from typing import List, Optional, Tuple
from pathlib import Path

class TerrainManager:
    """
    Manages loading and querying digital elevation models (DEM) and Clutter.
    Uses rasterio to seamlessly read elevations from local GeoTIFFs or VRTs.
    """
    def __init__(self, data_dir: str = "data_cache"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self._dataset = None
        self._load_datasets()
        
    def _load_datasets(self):
        """Finds all GeoTIFFs in the data_dir and creates a Virtual Raster (VRT)."""
        tif_files = list(self.data_dir.glob("*.tif"))
        if not tif_files:
            return
            
        # In a real heavy-duty scenario, we build a VRT. 
        # For simplicity if there's only a few files, we open the first one 
        # or merge them virtually.
        # We will hold onto the dataset reference.
        try:
            # Currently picking the first one, but could be extended to VRT mosaic
            self._dataset = rasterio.open(tif_files[0])
        except Exception as e:
            print(f"Failed to load DEM datasets: {e}")

    def get_elevation(self, lat: float, lon: float) -> float:
        """
        Samples the DEM dataset at the given latitude and longitude.
        Returns elevation in meters. Returns 0.0 if missing/water.
        """
        if self._dataset is None:
            return 0.0 # Return sea level if no DEM is loaded
            
        try:
            # Sample returns a generator of arrays
            # We yield the coordinates and grab the value
            # Note: order is (lon, lat) for rasterio (x, y)
            for val in self._dataset.sample([(lon, lat)]):
                # Typically valid data, check if nodata
                if val[0] == self._dataset.nodata:
                    return 0.0
                return float(val[0])
        except IndexError:
            # Out of bounds
            return 0.0
        return 0.0

    def get_profile(self, lats: List[float], lons: List[float]) -> List[float]:
        """
        Samples a full profile of elevations for given path coords.
        This is much faster than calling get_elevation iteratively.
        """
        if self._dataset is None:
            return [0.0] * len(lats)
            
        coords = [(lon, lat) for lat, lon in zip(lats, lons)]
        elevations = []
        try:
            for val in self._dataset.sample(coords):
                if val[0] == self._dataset.nodata:
                    elevations.append(0.0)
                else:
                    elevations.append(float(val[0]))
        except IndexError:
            # If path goes out of bounds we try to handle gracefully
            pass
            
        # Fill missing with 0.0
        while len(elevations) < len(lats):
            elevations.append(0.0)
            
        return elevations
