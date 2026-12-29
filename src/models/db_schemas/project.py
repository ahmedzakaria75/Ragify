from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Optional
from bson import ObjectId



class Project(BaseModel):

    _id : Optional[ObjectId] = None 
    project_id : str = Field(..., min_length=1)

    @field_validator("project_id")
    @classmethod
    def validate_project_id(cls, value):
        if not value.isalphanum():
            raise ValueError("project_id must be alphanumeric")

        return value 


    model_config = ConfigDict(arbitrary_types_allowed=True)


    



