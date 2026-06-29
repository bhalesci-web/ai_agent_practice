import os
import sys
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == "" or api_key is None:
    raise RuntimeError("API key not found")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
client = genai.Client(api_key=api_key)

messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]

for _ in range(20):
    # call the model, handle responses, etc.
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
        ),
    )

    for new_candidate in response.candidates:
        messages.append(new_candidate.content)
    
    function_responses = []

    if response.usage_metadata:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if response.function_calls is not None:
            for function_call in response.function_calls:
                result = call_function(function_call, args.verbose)
                function_responses.extend(result.parts)
                if not result.parts:
                    raise Exception("Error: The .parts list in types.Content is empty")
                if result.parts[0].function_response is None:
                    raise Exception("Error: The .parts[0] is None.")
                if result.parts[0].function_response.response is None:
                    raise Exception("Error: .function_response.response is None.")
                if args.verbose:
                    print(f"-> {result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            print(response.text)
            break
    else:
        raise RuntimeError("No usage metadata available")
else:
    print("Error: exceeded 20 attempts")
    sys.exit(1)