import os
import folium
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtCore import QUrl

class MapView(QWebEngineView):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.temp_map_file = os.path.abspath(os.path.join(os.path.dirname(__file__), "temp_map.html"))
        self.init_map(-23.5505, -46.6333, 10) # Default to Sao Paulo
        
    def init_map(self, lat: float, lon: float, zoom: int):
        """Generates a Folium map and loads it in the WebView."""
        m = folium.Map(
            location=[lat, lon],
            zoom_start=zoom,
            tiles="CartoDB dark_matter"  # Matches dark theme of the app
        )
        
        # Add basic marker for Tx
        folium.Marker([lat, lon], popup="Tx Location", icon=folium.Icon(color="red")).add_to(m)
        
        m.save(self.temp_map_file)
        self.load(QUrl.fromLocalFile(self.temp_map_file))

    def update_map(self, lat: float, lon: float):
        self.init_map(lat, lon, 12)
