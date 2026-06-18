from google import genai
from google.genai.errors import ServerError
import os, time
from dotenv import load_dotenv
import json

load_dotenv()

client = genai.Client(api_key=os.getenv("genai_api"))


def genai_answer(job_description, results):

    prompt = f"""
        You must answer only from the results "if no Result found return only 'Not Found'"
        check the job description and choose one of the cvs that is compatible with the job description
        answer from the results only
        and tell me why you picked the choosen cv from the results only
        add Reason: as a text before your reason
        Results:
        {json.dumps(results, indent=2)}


        Job Description:
        {job_description}
        """
    for i in range(5):
        try:
            response = client.models.generate_content(model="gemini-2.5-flash-lite", contents=prompt)
            return response.text
        except ServerError as e:
            wait = 2 ** i
            print(f"Attempt {i + 1}/5 failed: {e}")
            print(f"Retrying in {wait} seconds...")
            time.sleep(wait)

    raise RuntimeError("Gemini service is unavailable after 5 retries.")
