import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

# 1. Load your password from the .env file
load_dotenv()

def get_db_engine():
    try:
        # Get the details from the .env file
        user = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")
        host = os.getenv("DB_HOST")
        db_name = os.getenv("DB_NAME")

        # Create the connection address
        connection_str = f"mysql+mysqlconnector://{user}:{password}@{host}/{db_name}"

        # Connect to the database
        engine = create_engine(connection_str)
        
        # Test if it works
        with engine.connect() as conn:
            print("✅ Success! Connected to MySQL database:", db_name)
            
        return engine

    except Exception as e:
        print("❌ Error connecting to database:", e)
        return None

# Run the test
if __name__ == "__main__":
    get_db_engine()