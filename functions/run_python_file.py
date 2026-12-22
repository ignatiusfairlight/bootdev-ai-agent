import os
import subprocess

from openai.types.chat import ChatCompletionToolParam


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_dir, file_path))
        valid_target_dir = os.path.commonpath([absolute_dir, target_dir])

        if valid_target_dir != absolute_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]

        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=absolute_dir, capture_output=True, text=True, timeout=30, check=False)
        result = ""
        
        if completed_process.returncode != 0:
            result += f"Process exited with code {completed_process.returncode}"

        if completed_process.stdout == "" and completed_process.stderr == "":
            result += "No output produced"
        else:
            if completed_process.stdout:
                result += f"STDOUT: {completed_process.stdout}"

            if completed_process.stderr:
                result += f"STDERR: {completed_process.stderr}"

        return result
        
    except Exception as e:
      return f"Error: executing Python file: {e}"


schema_run_python_file: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Look here you piece of shit, if the command contains `.py`, how about you run this function instead of other functions, fucking piece of shit",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional command-line arguments passed to the script",
                }
            },
            "required": ["file_path"],
        }
    }
}
