#Find python classes and specify the type of data that we want our API to accept and return
#For data validation, to ensure that the data we receive is in the correct format

from typing import List, Optional, Dict
from datetime import datetime
from pydantic import BaseModel

class StoryOptionsSchema(BaseModel):
    text: str
    node_id: Optional[int] = None


#using this class as a parent class
class StoryNodeBase(BaseModel):
    content:str
    is_ending: bool= False
    is_winnning_ending:bool = False

#response for what api is gonna be(backend to frontend)
class CompleteStoryNodeResponse(StoryNodeBase):
    id:int
    options: List[StoryOptionsSchema] = []

    class Config:
        from_attributes = True

class StoryBase(BaseModel):
    title: str
    session_id: Optional[str] = None

    class Config:
        from_attributes = True

class CreateStoryRequest(BaseModel):
    theme:str


class CompleteStoryResponse(StoryBase):
    id:int
    created_at: datetime
    root_node:CompleteStoryNodeResponse
    all_nodes: Dict[int, CompleteStoryNodeResponse]

    class Config:
        from_attributes = True