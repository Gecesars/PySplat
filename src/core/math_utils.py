import math
from .site import Site

DEG2RAD = 1.74532925199e-02
EARTHRADIUS = 20902230.97
METERS_PER_MILE = 1609.344
METERS_PER_FOOT = 0.3048
KM_PER_MILE = 1.609344

def distance(site1: Site, site2: Site) -> float:
    """Returns the great circle distance in miles between any two site locations."""
    lat1 = site1.lat * DEG2RAD
    lon1 = site1.lon * DEG2RAD
    lat2 = site2.lat * DEG2RAD
    lon2 = site2.lon * DEG2RAD
    
    cos_angle = math.sin(lat1) * math.sin(lat2) + math.cos(lat1) * math.cos(lat2) * math.cos(lon1 - lon2)
    cos_angle = max(-1.0, min(1.0, cos_angle))
    
    return 3959.0 * math.acos(cos_angle)

def azimuth(source: Site, destination: Site) -> float:
    """Returns the azimuth (in degrees) to the destination as seen from the source."""
    dest_lat = destination.lat * DEG2RAD
    dest_lon = destination.lon * DEG2RAD
    src_lat = source.lat * DEG2RAD
    src_lon = source.lon * DEG2RAD
    
    cos_beta = math.sin(src_lat) * math.sin(dest_lat) + math.cos(src_lat) * math.cos(dest_lat) * math.cos(src_lon - dest_lon)
    cos_beta = max(-1.0, min(1.0, cos_beta))
    beta = math.acos(cos_beta)
    
    num = math.sin(dest_lat) - (math.sin(src_lat) * math.cos(beta))
    den = math.cos(src_lat) * math.sin(beta)
    
    if den == 0.0:
        fraction = 1.0 if num >= 0 else -1.0
    else:
        fraction = num / den
        
    fraction = max(-1.0, min(1.0, fraction))
    azim = math.acos(fraction)
    
    diff = dest_lon - src_lon
    if diff <= -math.pi:
        diff += 2 * math.pi
    if diff >= math.pi:
        diff -= 2 * math.pi
        
    if diff > 0.0:
        azim = 2 * math.pi - azim
        
    return azim / DEG2RAD

def reduce_angle(angle: float) -> int:
    """Normalizes the argument to an integer angle between 0 and 180 degrees"""
    temp = math.acos(math.cos(angle * DEG2RAD))
    return int(round(temp / DEG2RAD))

def lon_diff(lon1: float, lon2: float) -> float:
    """Returns the short path longitudinal difference"""
    diff = lon1 - lon2
    if diff <= -180.0:
        diff += 360.0
    if diff >= 180.0:
        diff -= 360.0
    return diff

def dec2dms(decimal: float) -> str:
    """Converts decimal degrees to DMS string."""
    sign = -1 if decimal < 0.0 else 1
    decimal = abs(decimal)
    
    a = math.floor(decimal)
    b = 60.0 * (decimal - a)
    c = math.floor(b)
    d = 60.0 * (b - c)
    
    degrees = int(a) * sign
    minutes = int(c)
    seconds = int(d)
    
    seconds = max(0, min(59, seconds))
    return f"{degrees}° {minutes}' {seconds}\""
