import os
from dotenv import load_dotenv
load_dotenv()
import argparse


from google import genai
from google.genai import types

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`


def main():
    #print("Hello from bootdev-llmaggent!")
    api_key = os.getenv("GEMENI_API_KEY")
    client = genai.Client(api_key=api_key)
    #model = genai.GenerativeModel("gemini-2.5-flash")
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages
    )
    
    if args.verbose:
        print("User prompt: " + args.user_prompt)
        print("Prompt tokens: " + str(response.usage_metadata.prompt_token_count))
        print("Response tokens: " + str(response.usage_metadata.candidates_token_count))
    
    print(response.text)


if __name__ == "__main__":
    main()
