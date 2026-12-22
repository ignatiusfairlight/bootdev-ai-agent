import os

from openai.types.chat import ChatCompletionToolParam


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_dir, file_path))
        valid_target_dir = os.path.commonpath([absolute_dir, target_dir])

        if valid_target_dir != absolute_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):
            return f'Error: "Cannot write to "{file_path}" as it is a directory'

        (os.makedirs(os.path.dirname(target_dir), exist_ok=True))

        with open(target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
      return f"Error: {e}"


schema_write_file: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Create a new markdown file in the selected directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to file",
                },
                "content": {
                    "type": "string",
                    "description": "The content of the new file",
                }
            },
            "required": ["file_path"],
        }
    }
}      
      