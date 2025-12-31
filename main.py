import os
from dotenv import load_dotenv
load_dotenv()
import argparse


from google import genai

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
# Now we can access `args.user_prompt`


def main():
    print("Hello from bootdev-llmaggent!")
    api_key = os.getenv("GEMENI_API_KEY")
    client = genai.Client(api_key=api_key)
    #model = genai.GenerativeModel("gemini-2.5-flash")
    
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=args.user_prompt
    )
    print("Prompt tokens: " + str(response.usage_metadata.prompt_token_count))
    print("Response tokens: " + str(response.usage_metadata.candidates_token_count))
    print(response.text)
    
    #contents = model.generate_content("Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    #print(contents.text)


if __name__ == "__main__":
    main()
