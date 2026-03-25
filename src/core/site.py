from dataclasses import dataclass

@dataclass
class Site:
    lat: float
    lon: float
    alt: float = 0.0
    name: str = ""
    filename: str = ""
