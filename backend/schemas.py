from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class SensorDataBase(BaseModel):
    sensor_id: str
    timestamp: datetime
    temperature: float
    humidity: float
    soil_moisture: float
    ph_level: Optional[float] = None
    nitrogen: Optional[float] = None
    phosphorus: Optional[float] = None
    potassium: Optional[float] = None

class SensorDataCreate(SensorDataBase):
    pass

class SensorData(SensorDataBase):
    id: int
    class Config:
        orm_mode = True

class ImageMetadata(BaseModel):
    filename: str
    location: str
    timestamp: datetime
    bands: List[str]
