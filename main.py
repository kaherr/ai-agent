import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("The API key was not found.")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
)

for i in range(20):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=config,
    )

    if response is None or response.usage_metadata is None:
        raise RuntimeError("The API request failed.")

    # args = parser.parse_args()

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    # print(response.text)

    function_call_results = []

    if response.function_calls:
        for function_call in response.function_calls:
            # print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call, args.verbose)
            if function_call_result.parts is None:
                raise Exception(f'Function response does not exist for "{function_call.name}"')
            
            if function_call_result.parts[0].function_response is None:
                raise Exception(f'Function response does not exist for "{function_call.name}"')
            
            if function_call_result.parts[0].function_response.response is None:
                raise Exception(f'Function response does not exist for "{function_call.name}"')
            
            function_call_results.append(function_call_result.parts[0])
            
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_call_results))
    else:

        print(response.text)
        break

print("Maximum number of iterations reached. Exiting the program.")
sys.exit(1)
