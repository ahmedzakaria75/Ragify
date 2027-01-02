from .BaseDataModel import BaseDataModel
from .enums import DataBaseEnum 
from .db_schemas import DataChunk 
from bson.objectid import ObjectId 
from pymongo import InsertOne

class ChunkModel(BaseDataModel):

    def __init__(self, db_client: object):
        super().__init__(db_client=db_client)
        self.collection = self.db_client[DataBaseEnum.COLLECTION_CHUNKS_NAME.value]


    async def create_chunk(self, chunk: DataChunk):

        result = await self.collection.insert_one(chunk.model_dump(by_alias=True,exclude_unset=True))
        chunk._id = result.inserted_id 
        return chunk 

    async def get_chunk(self, chunk_id: str):
        # when you enter the mongo transfer the _id to (ObjectID )
        # when you exit the mongo tranfer it to (str)

        result = await self.find_one({
                "_id":ObjectId(chunk_id)
            })

        if result is None : 
            return None

        return DataChunk(**result)

    async def insert_many_chunks(self, chunks :list, batch_size: int=100):

        for i in range(0, len(chunks), batch_size):
            batch = chunks[i:i+batch_size]

            operations = [
                InsertOne(chunk.model_dump(by_alias=True,exclude_unset=True))
                for chunk in batch
            ]

            await self.collection.bulk_write(operations)

        return len(chunks)

    async def delete_chunks_by_project_id(self, project_id: ObjectId):

        result = await self.collection.delete_many({
            "chunk_project_id":project_id
        })

        return result.deleted_count


        