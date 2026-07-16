from pydantic import BaseModel, Field
from typing import Literal
class DatasetFormatEval(BaseModel):
    id : int
    text_content : str = Field(min_length=1)
    category : Literal['feedback','support','billing']
    priority : int = Field(ge=1, le=5, description="Priority must be between 1 and 5")
    
