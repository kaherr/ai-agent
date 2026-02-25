import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if valid_target_file == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_file) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if target_file.endswith("py") == False:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python3", target_file]
        if args is not None:
            command.extend(args)

        output = subprocess.run(command, cwd=working_dir_abs, text=True, capture_output=True, timeout=30)

        output_string = ""

        if output.returncode != 0:
            output_string = f'Process exited with code {output.return_code}'

        if output.stdout is None and output.stderr is None:
            output_string = f'No output produced'

        output_string += f'STDOUT: {output.stdout}\nSTDERR: {output.stderr}'

        return output_string
        

    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file using the python 3 interpreter. Accepts additional command line arguments as an optional list",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the python file to run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional array of strings that can be passed as a command line argument along with the python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Arguments passed to the optional array as strings"
                ),
            ),
        },
    ),
)