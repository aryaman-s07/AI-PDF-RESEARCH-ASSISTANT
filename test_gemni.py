import os
from google import genai
from dotenv import load_dotenv
from google.genai.errors import APIError
load_dotenv()
client=genai.Client(api_key=os.getenv("API_KEY"))

def generate_answer(question,context):
    prompt=f"""You are a helpful AI assistant.

Answer the user's question using only the provided context.

If the answer is not present in the context, say:
"I couldn't find the answer in the document."
Context:{context}
Question:{question}"""  
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except APIError as error:

        print("Gemini API Error:", error)

        if error.code == 503:
            return (
                "The AI service is temporarily experiencing "
                "high demand. Please try again later."
            )

        return (
            "Sorry, the AI service encountered an error. "
            "Please try again."
        )

    except Exception as error:

        print("Unexpected Error:", error)

        return (
            "Something went wrong while generating the answer. "
            "Please try again."
        )

