import os

from openai.types.chat import ChatCompletionToolParam


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_dir, directory))
        valid_target_dir = os.path.commonpath([absolute_dir, target_dir])

        if valid_target_dir != absolute_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        results = ""
        for item in os.listdir(target_dir):
            result = f'- {item}: file_size={os.path.getsize(os.path.join(target_dir, item))} bytes, is_dir={os.path.isdir(os.path.join(target_dir, item))}\n'
            results += result

        return results
        
    except Exception as e:
      return f"Error: {e}"

    
schema_get_files_info: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
