import os
from dotenv import load_dotenv
load_dotenv()

from google import genai


def main():
    api_key = os.getenv("GEMENI_API_KEY")
    client = genai.Client(api_key=api_key)

    print("Available models:")
    for model in client.models.list():
        print(f"- {model.name}")
        if hasattr(model, 'supported_generation_methods'):
            print(f"  Supported methods: {model.supported_generation_methods}")


if __name__ == "__main__":
    main()
