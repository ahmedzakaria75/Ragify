from .BaseController import BaseController 
from fastapi import UploadFile
from models.enums import ResponseSignal
from .ProjectController import ProjectController
from werkzeug.utils import secure_filename
import os 



class DataController(BaseController):

    def __init__(self):
        super().__init__()
        self.convert_to_bytes= 1024 ** 2 


    def validate_uploaded_file(self,file:UploadFile):
        
        # validate type 
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPE:
            return False , ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value

        # validate size 
        if file.size  > self.app_settings.FILE_MAX_SIZE *self.convert_to_bytes:
            return False , ResponseSignal.FILE_SIZE_EXCEEDED.value

        return True , ResponseSignal.FILE_UPLOADED_SUCCESS.value

    def generate_uniqie_filepath(self,orig_file_name:str , project_id:str):

        random_key = self.generate_random_key()
        project_path = ProjectController().get_file_path(project_id=project_id)

        cleaned_file_name = self.get_clean_filename(orig_file_name=orig_file_name)

        new_file_path = os.path.join(project_path,
                                     random_key+"_"+cleaned_file_name)

        while os.path.exists(new_file_path):
            random_key = self.generate_random_key()
            new_file_path = os.path.join(
                                project_path,
                                random_key+"_"+cleaned_file_name
                                )

        return new_file_path , random_key+"_"+cleaned_file_name
            

    def get_clean_filename(self,orig_file_name: str):
        return secure_filename(orig_file_name)

        

