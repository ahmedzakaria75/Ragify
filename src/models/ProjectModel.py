from  .BaseDataModel import BaseDataModel 
from .db_schemas import Project
from .enums.DataBaseEnum import DataBaseEnum 

class ProjectModel(BaseDataModel):

    def __init__(self, db_client: object):
        super().__init__(db_client=db_client)
        self.collection= self.db_client[DataBaseEnum.COLLECTION_PROJECT_NAME.value]
        # mongo client(mongo conn) -> Database name (db_client)(ragify) -> collection 


# collection operations 

# insert new field in the data (create project)

    async def create_project(self, project: Project):

        result = await self.collection.insert_one(project.model_dump(by_alias=True,exclude_unset=True)) #- Sending data to MongoDB: model_dump()
        project._id = result.inserted_id 
        return project 

    
    async def get_project_or_create_one(self, project_id: str):

        record = await self.collection.find_one({
            "project_id":project_id
        })

        if record is None : 
            # create new project 
            project = Project(project_id=project_id)
            project = await self.create_project(project=project)

            return project 

        return Project(**record) # - Receiving data from MongoDB: Project(**record)


    async def get_all_projects(self, page :int =1 ,page_size: int =10 ):

        # count total number of documents  
        total_documents = await self.collection.count_documents({})

        # pagination - clalculate total number of pages 
        total_pages = total_documents // page_size 
        if total_documents % page_size > 0 : 
            total_pages += 1 

        cursor = self.collection.find({}).skip( (page-1) * page_size).limit(page_size)
        projects=[]
        async for document in cursor : 
            projects.append(
                Project(**document)
            )

        return projects  # - Receiving data from MongoDB: Project(**record)
        #When data comes back from MongoDB, we use Pydantic as a structured wrapper (cover) around the dictionary





# 1\. **Insert:** Use the Pydantic schema to validate the fields and data types before saving the record in MongoDB.

# 2\. **Search:** Use the `project_id` directly to find the record without needing the complete schema.

# 3\. **Return:** Convert the retrieved dictionary into a Pydantic model to validate its structure and data types.
