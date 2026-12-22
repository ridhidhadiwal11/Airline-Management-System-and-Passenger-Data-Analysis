import pandas as pd
from pymongo import MongoClient

# Load the CSV file into a Pandas DataFrame
file_path = 'airline.csv'
df = pd.read_csv(file_path)

# MongoDB connection setup
client = MongoClient('mongodb://localhost:27017/')  # Update with your MongoDB URI if different
db = client['airline_database']  # Create or switch to the 'airline_database'
collection = db['airline_data']  # Create or switch to the 'airline_data' collection

# Insert the data into the MongoDB collection
data_dict = df.to_dict("records")  # Convert DataFrame to dictionary format
collection.insert_many(data_dict)  # Insert data into MongoDB

print("Data inserted successfully into MongoDB")
