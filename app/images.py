from dotenv import load_dotenv
from imagekitio import ImageKit
import os 

load_dotenv()

IMAGEKIT_PRIVATE_KEY = os.environ.get("IMAGEKIT_PRIVATE_KEY")
if not IMAGEKIT_PRIVATE_KEY:
    raise RuntimeError("IMAGEKIT_PRIVATE_KEY is not set in enviroment variables.")


imagekit = ImageKit(
    private_key=IMAGEKIT_PRIVATE_KEY
)



PUBLIC_KEY=os.environ.get("IMAGEKIT_PUBLIC_KEY")
URL_ENDPOINT = os.environ.get("IMAGEKIT_URL")