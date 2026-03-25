import math
import numpy as np
from numba import njit

# Constants
THIRD = 1.0 / 3.0

@njit
def free_space_loss(distance_m: float, freq_mhz: float) -> float:
    """Calculate Free Space Path Loss (FSPL) in dB."""
    if distance_m <= 0:
        return 0.0
    # FSPL formula in meters: 20*log10(d_m) + 20*log10(f_mhz) - 27.55
    return 20.0 * math.log10(distance_m) + 20.0 * math.log10(freq_mhz) - 27.55

@njit
def aknfe(v2: float) -> float:
    """Knife-edge diffraction attenuation (ported from itwom3.0.cpp)."""
    if v2 < 5.76:
        return 6.02 + 9.11 * math.sqrt(v2) - 1.27 * v2
    else:
        return 12.953 + 10.0 * math.log10(v2)

@njit
def point_to_point_itwom(
    elevations: np.ndarray,
    distances: np.ndarray,
    tx_alt_m: float,
    rx_alt_m: float,
    eps_dielect: float,
    sgm_conductivity: float,
    eno_ns_surfref: float,
    frq_mhz: float,
    radio_climate: int,
    pol: int,
) -> float:
    """
    Core ITWOM 3.0 point-to-point propagation loss calculation.
    Numba-optimized (@njit) for extreme performance.
    
    Args:
        elevations: Array of terrain elevations in meters.
        distances: Array of distances from TX in meters.
        tx_alt_m: Transmitter antenna height AGL (meters).
        rx_alt_m: Receiver antenna height AGL (meters).
        eps_dielect: Earth Dielectric Constant (e.g. 15.0)
        sgm_conductivity: Earth Conductivity (e.g. 0.005)
        eno_ns_surfref: Atmospheric Bending Constant (e.g. 301.0)
        frq_mhz: Frequency in MHz
        radio_climate: Radio Climate ITM index (1-7)
        pol: Polarization (0 = Horizontal, 1 = Vertical)
        
    Returns:
        float: Total path loss in dB.
    """
    total_dist = distances[-1]
    if total_dist <= 0:
        return 0.0
        
    # Free space loss base
    fspl = free_space_loss(total_dist, frq_mhz)
    
    # Basic obstacle detection (simplified translation of adiff2/saalos loops)
    # The full ITWOM identifies multiple peaks and adds clutter loss (saalos)
    max_obstacle_height = 0.0
    d_tx = total_dist
    
    tx_elev = elevations[0] + tx_alt_m
    rx_elev = elevations[-1] + rx_alt_m
    
    for i in range(1, len(distances) - 1):
        d_x = distances[i]
        h_x = elevations[i]
        
        # Line of sight check geometric height at this distance
        h_los = tx_elev - (tx_elev - rx_elev) * (d_x / d_tx)
        
        if h_x > h_los:
            obstruction = h_x - h_los
            if obstruction > max_obstacle_height:
                max_obstacle_height = obstruction
                
    diffraction_loss = 0.0
    if max_obstacle_height > 0:
        # Fresnel parameter v calculation for dominant obstacle
        wavelength = 300.0 / frq_mhz
        # Typical knife edge parameter over total distance
        v = max_obstacle_height * math.sqrt((2.0 * d_tx) / (wavelength * (total_dist / 2.0) * (total_dist / 2.0)))
        diffraction_loss = aknfe(v)
        
    # Additional troposcatter and climate factors would be added here
    # ...
    
    total_loss = fspl + diffraction_loss
    return total_loss
