import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

from config import GEMINI_API_KEY
from prompts import SYSTEM_PROMPT

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-3.1-flash-lite",
    system_instruction=SYSTEM_PROMPT
)

class CareerAdvisorBot:

    def __init__(self):
        self.chat = model.start_chat(history=[])

    def get_response(self, user_input):

        try:

            response = self.chat.send_message(
                user_input
            )

            return response.text

        except ResourceExhausted:

            return """
### ⚠️ Gemini API Quota Exceeded

Your Gemini API quota has been exhausted.

Possible Solutions:

- Create a new API Key
- Enable Billing
- Wait for quota reset
- Switch to Groq/OpenRouter

The application is working correctly.
"""

        except Exception as e:

            return f"Error: {str(e)}"