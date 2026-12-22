import argparse
import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from call_function import available_functions, call_function
from prompts import system_prompt


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError("API KEY NOT FOUND")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    for _ in range(10):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0,
        ) 
    
        if response.usage is None:
            raise RuntimeError("what the fuck is going on")
    
        if args.verbose:
            print(f"User prompt: {args}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        
        message = response.choices[0].message
        messages.append(message)     
    
        if message.tool_calls:
            for tool_call in message.tool_calls:
                if tool_call.type == "function":
                    result_message = call_function(tool_call, args.verbose)
                    messages.append(result_message)
    
                    if not result_message.get("content"):
                                raise RuntimeError(f"Empty function response for {tool_call.function.name}")
                    if args.verbose:
                            print(f"-> {result_message['content']}")
        else:
            print(response.choices[0].message.content)
            break
    else:
        print("I failed to do what's needed because I'm a dumb clanker")
        sys.exit(1)


if __name__ == "__main__":
    main()
