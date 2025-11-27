import os
from google import genai
from google.genai import types

# Require user to set an API key or credentials before running
if not (os.getenv("GEMINI_API_KEY") or os.getenv("GENAI_API_KEY") or os.getenv("GOOGLE_APPLICATION_CREDENTIALS")):
    print("Error: missing credentials. Set GEMINI_API_KEY, GENAI_API_KEY, or GOOGLE_APPLICATION_CREDENTIALS and re-run.")
    raise SystemExit(1)

client = genai.Client()


def main():
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Show me the top 5 anime of this year. Provide a brief description for each.",
    )

    print(response.text)


if __name__ == "__main__":
    main()