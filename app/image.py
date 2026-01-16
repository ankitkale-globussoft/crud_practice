import os
from imagekitio import ImageKit
from dotenv import load_dotenv

load_dotenv()

# ImageKit 5.x initialization uses private_key. 
# base_url defaults to https://api.imagekit.io - do not override with delivery URL.
imagekit = ImageKit(
    private_key=os.getenv("IMAGEKIT_PRIVATE_KEY"),
)