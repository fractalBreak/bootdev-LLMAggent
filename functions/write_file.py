import os   
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)   
def write_file(working_directory, file_path, content):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_subpath = os.path.commonpath([target_path, working_directory_abs]) == working_directory_abs
        if not valid_subpath:
            raise ValueError(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        isdir = os.path.isdir(target_path)
        if isdir:
            raise ValueError(f'Error: Cannot write to "{file_path}" as it is a directory')
        # Create the directory if it doesn't exist
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        with open(target_path, 'w') as file:
            file.write(content)
    except Exception as e:
        return str(e)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'