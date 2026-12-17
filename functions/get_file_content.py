import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_dir, file_path))
        valid_target_dir = os.path.commonpath([absolute_dir, target_dir])

        if valid_target_dir != absolute_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir, "r") as f:
            content = f.read(MAX_CHARS)

            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
        
    except Exception as e:
      return f"Error: {e}" 