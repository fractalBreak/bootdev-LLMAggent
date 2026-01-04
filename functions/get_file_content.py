from config import get_file_content_max_chars
import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file relative to the working directory, with a maximum character limit",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
    ),
)
def get_file_content(working_directory, file_path):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_subpath = os.path.commonpath([target_path, working_directory_abs]) == working_directory_abs
        if not valid_subpath:
            raise ValueError(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_path):
            raise ValueError(f'Error: File not found or is not a regular file: "{file_path}"')
        
        with open(target_path, 'r') as file:
            content = file.read(get_file_content_max_chars)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {get_file_content_max_chars} characters]'
            return content
    except Exception as e:
        return str(e)