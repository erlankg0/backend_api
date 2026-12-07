from pydantic import Field, BaseModel, ConfigDict
from .enum import RequestKey

class RequestCreate(BaseModel):
     model_config = ConfigDict(
            str_strip_whitespace=True,
            extra="ignore",
            populate_by_name=True,
        )
     
     title: str = Field(
      description='Названия',
      examples=['Деская кровать', 'плед']   
     )
     
     icon: str = Field(
         description='Иконка',
         examples=RequestKey.BABY_COT
     )
     
     

class RequestResponse(BaseModel):
    id: str
    title: str
    icon: str
    