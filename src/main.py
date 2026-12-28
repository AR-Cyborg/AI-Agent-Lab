import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Retrieve API key
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Send a prompt
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an AI agent is in simple terms."
)

# Display response
print(response.text)
