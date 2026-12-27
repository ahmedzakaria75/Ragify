from pydantic import BaseModel


class ProcessRequest(BaseModel):

    file_id:str
    chunk_size:int =100
    chunk_overlap:int =20
    