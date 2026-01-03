import os
import subprocess
from argparse import ArgumentParser   

def run_python_file(working_directory, file_path, args=None):
    try:    
        # Check if file is valid
        working_directory_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_subpath = os.path.commonpath([target_path, working_directory_abs]) == working_directory_abs
        if not valid_subpath:
            raise ValueError(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_path):
            raise ValueError(f'Error: "{file_path}" does not exist or is not a regular file')
        if not target_path.endswith('.py'):
            raise ValueError(f'Error: "{file_path}" is not a Python file')

        # Run the file
        command = ["python", target_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command, cwd=working_directory_abs, text=True, capture_output=True, timeout=30, check=True)
        output = ""
        returncode = completed_process.returncode
        if returncode != 0:
            output += f"Process exited with code {returncode}"
        if completed_process.stdout is None and completed_process.stderr is None:
            output += "No output produced"
        else:
            output += f"STDOUT:{completed_process.stdout}\n"
            output += f"STDERR:{completed_process.stderr}\n"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    return f'Successfully ran "{file_path}"'
    
        