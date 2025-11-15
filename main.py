from functools import partial
import logging
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from config.strings import SYSTEM_PROMPT, WORKING_DIR
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself (optional, can be omitted).",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Displays the file content by it's relative path constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file name to display, relative to the working directory. Is a mandatory parameter.",
            ),
        },
    ),
)


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the file content by it's relative path constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file name to write content in, relative to the working directory. Is a mandatory parameter.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be stored in the file. Is a mandatory parameter.",
            ),
        },
    ),
)


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file by it's relative path constrained to the working directory, returning results as a formatted string.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The `.py` file name to execute, relative to the working directory. Is a mandatory parameter.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="A list of additional arguments to run the `.py` script with. Optional.",
            ),
        },
    ),
)


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

funcs_to_call = {
    "get_files_info": partial(get_files_info, WORKING_DIR),
    "get_file_content": partial(get_file_content, WORKING_DIR),
    "write_file": partial(write_file, WORKING_DIR),
    "run_python_file": partial(run_python_file, WORKING_DIR),
}

def call_function(function_call_part: types.FunctionCall, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    try:
        res = funcs_to_call[function_call_part.name](**function_call_part.args)
    except KeyError:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    except Exception as e:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unexpected error {e}"},
                )
            ],
        )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": res},
            )
        ],
    )


def main():
    if len(sys.argv) < 2:
        print('Parameters expected: "Prompt" [--verbose]')
        exit(1)
    request = sys.argv[1]
    is_verbose = len(sys.argv) > 2 and "--verbose" in sys.argv[2:]
    if is_verbose: print(f"User prompt: {request}")
    logging.getLogger("google_genai.types").setLevel(logging.ERROR)

    messages = [
        types.Content(role="user", parts=[types.Part(text=request)]),
    ]
    for _ in range(20):
        load_dotenv("gptAgent.env")
        api_key = os.environ.get("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=SYSTEM_PROMPT
            ),
        )

        if response.text: print(response.text)


        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)
                    # messages.append(
                    #     types.Content(role="model", parts=candidate.content)
                    # )

        function_calls = [] if not response.function_calls else response.function_calls
        for function_call_part in function_calls:
            # print(f"Calling function: {function_call_part.name}({function_call_part.args})")
            func_call_resp = call_function(function_call_part, is_verbose)
            try:
                func_response = func_call_resp.parts[0].function_response.response
                func_response_str = '\n'.join(f"{k}\n{v}"
                    for k, v in func_response.items())
                print(f"-> {func_response_str}")
                messages.append(
                    types.Content(role="user", parts=[types.Part(text=func_response_str)])
                )
            except Exception as e:
                raise "Fatal exception {e}"
            
        if is_verbose:
            meta_data = response.usage_metadata;
            print(f"Prompt tokens: {meta_data.prompt_token_count}")
            print(f"Response tokens: {meta_data.candidates_token_count}")

        if not response.text and not function_calls: break

if __name__ == "__main__":
    main()
