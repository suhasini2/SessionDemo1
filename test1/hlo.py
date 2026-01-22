from dotenv import load_dotenv
import os

load_dotenv()

apikey=os.getenv("APIKey")
db=os.getenv("database")

print(f"{apikey} {db}")