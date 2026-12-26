from helpers.config import get_settings, Settings
import os 
import secrets
import string

class BaseController:

    def __init__(self):
        self.app_settings = get_settings()
        self.src_dir = os.path.dirname(os.path.dirname(__file__))
        self.files_path = os.path.join(self.src_dir ,
                                        "assets/files")



    def generate_random_key(self,length=12):
        characters = string.ascii_letters + string.digits
        return ''.join(secrets.choice(characters) for _ in range(length))
            