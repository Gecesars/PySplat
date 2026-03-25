import pyqtgraph as pg
from PySide6.QtWidgets import QWidget, QVBoxLayout

class ProfileView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
        
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Configure plotting widget
        self.plot_widget = pg.PlotWidget(title="Terrain & Line of Sight Profile")
        self.plot_widget.setBackground('#1e1e1e')
        self.plot_widget.showGrid(x=True, y=True, alpha=0.3)
        self.plot_widget.setLabel('left', 'Elevation', units='m')
        self.plot_widget.setLabel('bottom', 'Distance', units='km')
        
        # Initial empty plots
        self.terrain_line = self.plot_widget.plot(pen=pg.mkPen(color='#8B4513', width=2), fillLevel=0, brush=(139, 69, 19, 100))
        self.los_line = self.plot_widget.plot(pen=pg.mkPen(color='#00FF00', width=2, style=pg.QtCore.Qt.DashLine))
        self.fresnel_line = self.plot_widget.plot(pen=pg.mkPen(color='#FF00FF', width=1))
        
        layout.addWidget(self.plot_widget)
        
    def plot_profile(self, distances_km, elevations_m, los_m, fresnel_m):
        """Updates the plot with new profile data."""
        self.terrain_line.setData(distances_km, elevations_m)
        self.los_line.setData(distances_km, los_m)
        self.fresnel_line.setData(distances_km, fresnel_m)
        
        self.plot_widget.autoRange()
