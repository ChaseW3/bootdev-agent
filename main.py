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

if not api_key:
    raise RuntimeError("GEMINI_API_KEY not found in environment variables.")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
max_iterations = 20

for _ in range(max_iterations):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
    )

    if not response.usage_metadata:
        raise RuntimeError("Usage metadata is missing from the response.")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if not response.function_calls:
        print(response.text)
        break

    while response.function_calls:
        function_responses = []

        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
            call_function_response = call_function(function_call, verbose=args.verbose)

            function_parts = call_function_response.parts if call_function_response.parts else []
            if not function_parts:
                raise RuntimeError("Function call response is missing content parts.")

            function_response_part = function_parts[0]

            if not function_response_part.function_response:
                raise RuntimeError("Function call response part is missing function response data.")

            if not function_response_part.function_response.response:
                raise RuntimeError("Function call response part is missing the actual response data.")

            function_responses.append(function_response_part)

            if args.verbose:
                print(f"-> {call_function_response.parts[0].function_response.response}")

        messages.append(response.candidates[0].content)
        messages.append(types.Content(role="tool", parts=function_responses))
        break
else:
    print(
        f"Error: reached maximum iterations ({max_iterations}) without receiving a final response from the model.",
        file=sys.stderr,
    )
    print(
        "The model may be stuck in a function-calling loop, or a tool response may be invalid.",
        file=sys.stderr,
    )
    sys.exit(1)

