import os
from dotenv import load_dotenv
load_dotenv()
import argparse
from agent.prompts import system_prompt
from config import model_name
import types
from agent.call_function import available_functions, call_function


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
        model=model_name, 
        contents=messages, 
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
    )
    
    if args.verbose:
        print("User prompt: " + args.user_prompt)
        print("Prompt tokens: " + str(response.usage_metadata.prompt_token_count))
        print("Response tokens: " + str(response.usage_metadata.candidates_token_count))
    
    print(response.text)
    for function_call in response.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
        function_result = call_function(function_call, verbose=args.verbose)
        if not function_result.parts[0]:
            raise Exception("No parts in parts list.")
        function_response = function_result.parts[0].function_response
        if not function_response:
            raise Exception("No function response.")
        if function_response.response:
            print(f"Function response: {function_response.response}")
        function_results = [function_result.parts[0]]
        if args.verbose:
            print(f"-> {function_result.parts[0].function_response.response}")        


    
    


if __name__ == "__main__":
    main()
