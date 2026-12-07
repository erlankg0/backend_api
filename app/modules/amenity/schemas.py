from pydantic import Field, BaseModel, ConfigDict
from .enum import AmenityKey

class AmenityCreate(BaseModel):
     model_config = ConfigDict(
            str_strip_whitespace=True,
            extra="ignore",
            populate_by_name=True,
        )
     
     title: str = Field(
      description='Названия',
      examples=['Wi-Fi', 'Balcony']   
     )
     
     icon: str = Field(
         description='Иконка',
         examples=AmenityKey.WIFI
     )
     
     

class AmemityResponse(BaseModel):
    id: str
    title: str
    icon: str
    