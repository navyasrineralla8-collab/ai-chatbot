import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
# Create Gemini client
client = genai.Client(api_key=api_key)

# Function to get response
def get_response(question):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )
    return response.text