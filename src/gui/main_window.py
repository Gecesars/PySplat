from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton, QDockWidget, QFormLayout, 
    QLineEdit, QComboBox, QDoubleSpinBox, QSpinBox
)
from src.gui.views.map_view import MapView
from src.gui.views.profile_view import ProfileView
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySplat - Modern Coverage Analysis")
        self.resize(1200, 800)
        
        self._setup_ui()
        
    def _setup_ui(self):
        # Central Widget (Map View Placeholder)
        self.central_widget = QWidget()
        layout = QVBoxLayout(self.central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        self.map_view = MapView()
        layout.addWidget(self.map_view)
        self.setCentralWidget(self.central_widget)
        
        # Tx Dock
        self.tx_dock = QDockWidget("Transmitter (Tx) Parameters", self)
        self.tx_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        tx_widget = QWidget()
        tx_layout = QFormLayout(tx_widget)
        
        self.tx_lat = QLineEdit("-23.5505")
        self.tx_lon = QLineEdit("-46.6333")
        self.tx_alt = QDoubleSpinBox()
        self.tx_alt.setRange(0, 10000)
        self.tx_alt.setValue(100.0)
        self.tx_alt.setSuffix(" m")
        
        tx_layout.addRow("Latitude:", self.tx_lat)
        tx_layout.addRow("Longitude:", self.tx_lon)
        tx_layout.addRow("Height AGL:", self.tx_alt)
        
        self.tx_dock.setWidget(tx_widget)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.tx_dock)

        # Environment Dock
        self.env_dock = QDockWidget("Environment & ITWOM", self)
        env_widget = QWidget()
        env_layout = QFormLayout(env_widget)
        
        self.freq_spin = QDoubleSpinBox()
        self.freq_spin.setRange(20, 20000)
        self.freq_spin.setValue(439.25)
        self.freq_spin.setSuffix(" MHz")
        
        self.climate_combo = QComboBox()
        self.climate_combo.addItems([
            "1: Equatorial",
            "2: Continental Subtropical",
            "3: Maritime Subtropical",
            "4: Desert",
            "5: Continental Temperate",
            "6: Maritime Temperate (Land)",
            "7: Maritime Temperate (Sea)"
        ])
        self.climate_combo.setCurrentIndex(4) # Default to 5
        
        self.calc_btn = QPushButton("Calculate Coverage")
        self.calc_btn.setStyleSheet("background-color: #0d6efd; color: white; padding: 8px; border-radius: 4px; font-weight: bold;")
        
        env_layout.addRow("Frequency:", self.freq_spin)
        env_layout.addRow("Climate:", self.climate_combo)
        env_layout.addRow("", self.calc_btn)
        
        self.env_dock.setWidget(env_widget)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.env_dock)
        
        # Terrain Profile Dock
        self.profile_dock = QDockWidget("Terrain Profile", self)
        self.profile_view = ProfileView()
        self.profile_dock.setWidget(self.profile_view)
        # Use BottomDockWidgetArea
        from PySide6.QtCore import Qt
        self.addDockWidget(Qt.BottomDockWidgetArea, self.profile_dock)
