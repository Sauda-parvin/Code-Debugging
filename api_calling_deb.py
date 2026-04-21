from google import genai
from dotenv import load_dotenv
import os , io
from gtts import gTTS
from PIL import Image


#loading the environment variable
load_dotenv()

my_api_key = os.getenv("Gemini_API_KEY")

#initializing a client
client = genai.Client(api_key= my_api_key)


# Note
def code_debugger(image):

    prompt = """Debug the picture in note format at max 100 words
    make sure to add necessary markdown to differentiate different section"""


    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[image, prompt]
    )
    
    return response.text 