import math
from typing import List, Tuple

# Constants
EARTH_RADIUS_FEET = 20902230.97
METERS_PER_FOOT = 0.3048

def calculate_los_and_fresnel_heights(
    distances_ft: List[float], 
    elevations_ft: List[float],
    tx_alt_ft: float,
    rx_alt_ft: float,
    freq_mhz: float = 0.0,
    fzone_clearance: float = 0.6
) -> Tuple[float, float, float]:
    """
    Given a terrain profile (distances and elevations in feet from TX to RX),
    calculates the minimum antenna heights required at the RX to clear:
    1. Line of Sight (LOS)
    2. First Fresnel Zone
    3. Fractional Fresnel Zone (e.g. 60%)

    Returns a tuple of (min_rx_los, min_rx_f1, min_rx_fpt6) in feet AGL.
    If no raising is needed, returns the original rx_alt_ft.
    """
    if len(distances_ft) < 2 or len(distances_ft) != len(elevations_ft):
        return rx_alt_ft, rx_alt_ft, rx_alt_ft

    d_tx = distances_ft[-1]  # Total distance from TX to RX
    
    # Original heights relative to Earth center
    h_t = tx_alt_ft + elevations_ft[0] + EARTH_RADIUS_FEET
    h_r_orig = rx_alt_ft + elevations_ft[-1] + EARTH_RADIUS_FEET
    
    h_r_los = h_r_orig
    h_r_f1 = h_r_orig
    h_r_fpt6 = h_r_orig
    
    wavelength_ft = 984.25 / freq_mhz if freq_mhz > 0 else 0.0

    # Iteratively check every point along the path
    for i in range(1, len(distances_ft) - 1):
        d_x = distances_ft[i]
        h_x = elevations_ft[i] + EARTH_RADIUS_FEET
        
        # 1. Line Of Sight (LOS)
        # Cosine rule to check if current point h_x blocks LOS
        cos_test_angle = ((h_r_los**2) + (d_x**2) - (h_x**2)) / (2.0 * h_r_los * d_x)
        cos_tx_angle = ((h_r_los**2) + (d_tx**2) - (h_t**2)) / (2.0 * h_r_los * d_tx)
        
        while cos_tx_angle > cos_test_angle:
            h_r_los += 1.0 # Raise RX by 1 foot
            cos_test_angle = ((h_r_los**2) + (d_x**2) - (h_x**2)) / (2.0 * h_r_los * d_x)
            cos_tx_angle = ((h_r_los**2) + (d_tx**2) - (h_t**2)) / (2.0 * h_r_los * d_tx)

        # 2. Fresnel Zones
        if freq_mhz > 0.0:
            # First Fresnel Zone (100%)
            cos_tx_angle_f1 = ((h_r_f1**2) + (d_tx**2) - (h_t**2)) / (2.0 * h_r_f1 * d_tx)
            h_los_f1 = math.sqrt(h_r_f1**2 + d_x**2 - 2 * h_r_f1 * d_x * cos_tx_angle_f1)
            h_f = h_los_f1 - math.sqrt(wavelength_ft * d_x * (d_tx - d_x) / d_tx)
            
            while h_f < h_x:
                h_r_f1 += 1.0
                cos_tx_angle_f1 = ((h_r_f1**2) + (d_tx**2) - (h_t**2)) / (2.0 * h_r_f1 * d_tx)
                h_los_f1 = math.sqrt(h_r_f1**2 + d_x**2 - 2 * h_r_f1 * d_x * cos_tx_angle_f1)
                h_f = h_los_f1 - math.sqrt(wavelength_ft * d_x * (d_tx - d_x) / d_tx)

            # Fractional Fresnel Zone
            cos_tx_angle_fpt6 = ((h_r_fpt6**2) + (d_tx**2) - (h_t**2)) / (2.0 * h_r_fpt6 * d_tx)
            h_los_fpt6 = math.sqrt(h_r_fpt6**2 + d_x**2 - 2 * h_r_fpt6 * d_x * cos_tx_angle_fpt6)
            h_f = h_los_fpt6 - fzone_clearance * math.sqrt(wavelength_ft * d_x * (d_tx - d_x) / d_tx)
            
            while h_f < h_x:
                h_r_fpt6 += 1.0
                cos_tx_angle_fpt6 = ((h_r_fpt6**2) + (d_tx**2) - (h_t**2)) / (2.0 * h_r_fpt6 * d_tx)
                h_los_fpt6 = math.sqrt(h_r_fpt6**2 + d_x**2 - 2 * h_r_fpt6 * d_x * cos_tx_angle_fpt6)
                h_f = h_los_fpt6 - fzone_clearance * math.sqrt(wavelength_ft * d_x * (d_tx - d_x) / d_tx)

    # Convert back to AGL
    rx_los_agl = h_r_los - EARTH_RADIUS_FEET - elevations_ft[-1]
    rx_f1_agl = h_r_f1 - EARTH_RADIUS_FEET - elevations_ft[-1]
    rx_fpt6_agl = h_r_fpt6 - EARTH_RADIUS_FEET - elevations_ft[-1]
    
    return rx_los_agl, rx_f1_agl, rx_fpt6_agl
