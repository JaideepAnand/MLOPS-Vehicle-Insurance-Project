import sys
import pandas as pd
import numpy as np
from typing import Optional

from src.configuration.mongo_db_connection import MongoDBClient
from src.constants import DATABASE_NAME
from src.exception import MyException

class Proj1Data:
    """
    A class to export MongoDB data into a pandas DataFrame."""
    def __init__(self)->None:
        """
        Initializes the MongoDB Connection
        """
        try:
            self.mongo_client = MongoDBClient(database_name=DATABASE_NAME)
        except Exception as e:
            raise MyException(e,sys)

    def export_collection_as_dataframe(self,collection_name:str, database_name:Optional[str]=None)->pd.DataFrame:
        """
        Exports the specified MongoDB collection as a pandas DataFrame.

        Parameters:
        ----------
        collection_name : str
            The name of the MongoDB collection to export.
        database_name : Optional[str], optional
            The name of the MongoDB database. If not provided, the default database is used.

        Returns:
        -------
        pd.DataFrame
            A pandas DataFrame containing the data from the specified MongoDB collection.
        """
        try:
            if database_name is None:
                database_name = self.mongo_client.database_name
            
            # Access the specified collection
            collection = self.mongo_client.database[collection_name]
            
            # Fetch all documents from the collection and convert to a list
            data = list(collection.find())
            
            # Convert the list of documents to a pandas DataFrame
            df = pd.DataFrame(data)
            
            return df
        
        except Exception as e:
            raise MyException(e, sys)
