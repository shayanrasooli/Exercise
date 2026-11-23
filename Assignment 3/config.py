import os
from dotenv import load_dotenv

load_dotenv()

FILE_PATH = os.getenv("FILE_PATH")
APP_NAME = os.getenv("APP_NAME")

if __name__ == "__main__":
    print(FILE_PATH)
    print(APP_NAME)