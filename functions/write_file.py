import os   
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