import stat
from unittest import expectedFailure

from fastapi import FastAPI, APIRouter, Depends, UploadFile, status, Request 
from fastapi.responses import JSONResponse 
import os 
from helpers.config import get_settings, Settings
from controllers import DataController, ProjectController, ProcessController 
import aiofiles
from models.enums import ResponseSignal
import logging 
from routes import ProcessRequest
from models import ProjectModel, ChunkModel
from models.db_schemas import DataChunk 
# we import Reuest so we can access app.db_client 

logger = logging.getLogger("uvicorn.error")


data_rotuer = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1/data"]
)

@data_rotuer.post("/Upload/{project_id}")
async def upload_data(request:Request, project_id : str , file:UploadFile,
                app_settings : Settings = Depends(get_settings)):


    project_model = ProjectModel(db_client=request.app.db_client)
    project = await project_model.get_project_or_create_one(project_id=project_id)

    # validate the file properties
    datacontroller =DataController()
    is_valid , result_signal = datacontroller.validate_uploaded_file(file=file)

    if not is_valid :
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content= result_signal
        )

    # find project path if exist download it chunk by chunk 
    project_controller = ProjectController()
    project_dir_path = project_controller.get_file_path(project_id=project_id)
    file_path , file_id= datacontroller.generate_uniqie_filepath(orig_file_name=file.filename,project_id=project_id)

    try:
        async with aiofiles.open(file_path, mode='wb') as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e :
         logger.error(f"error while uploading file : {e}")
         
         return JSONResponse(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    content= ResponseSignal.FILE_UPLOADED_FAILED.value
                ) 


    return JSONResponse(
        content={
            "signal": ResponseSignal.FILE_UPLOADED_SUCCESS.value,
            "file_id" : file_id,
            "project_id":str(project.id)
        }
    )


@data_rotuer.post("/process/{project_id}")
async def process_endpoint(request:Request, project_id:str, process_request : ProcessRequest):

    project_model = ProjectModel(db_client=request.app.db_client)
    project = await project_model.get_project_or_create_one(project_id=project_id)
    

    file_id = process_request.file_id
    chunk_size = process_request.chunk_size
    chunk_overlap = process_request.chunk_overlap
    do_reset = process_request.do_reset

    # load the file and chunk its content in process contrller 
    process_controller = ProcessController(project_id=project_id)

    file_content = process_controller.get_file_content(file_id=file_id)

    file_chunks = process_controller.process_file_content(
        file_id=file_id,
        file_content=file_content,
        chunk_size=chunk_size,
        overlap_size=chunk_overlap
    )

    if file_chunks is None or len(file_chunks) == 0 : 
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal" : ResponseSignal.PROCESSING_FAILED.value
            }
        )

    file_chunks_records = [
        DataChunk(
            chunk_text=chunk.page_content,
            chunk_metadata=chunk.metadata, 
            chunk_order=i+1, 
            chunk_project_id= project.id
        )
        for i, chunk in enumerate(file_chunks)
    ]
        
    chunk_model = ChunkModel(db_client=request.app.db_client)

    if do_reset ==1 :
        _=await chunk_model.delete_chunks_by_project_id(project_id=project.id)

    no_records = await chunk_model.insert_many_chunks(chunks=file_chunks_records)

    return JSONResponse(
        content={
            "signal": ResponseSignal.PROCESSING_SUCCESS.value,
            "inserted_chunks": no_records
        }
    )







    
    





