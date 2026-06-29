import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python (.py) file from a working directory (example: run main.py or run tests.py).",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the Python file to execute.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the script, in order.",
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        #Gets the path to the working directory based on current directory
        working_dir_abs = os.path.abspath(working_directory)
        #Gets full path to file
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_file) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        try:
            command = ["python", target_file]
            output = ""
            if args is not None:
                command.extend(args)
            result = subprocess.run(command, cwd=working_dir_abs,capture_output=True, text=True, timeout=30)
            if result.returncode != 0:
                output += f"Process exited with code {result.returncode}\n"
            if not result.stdout and not result.stderr:
                output += f"No output produced\n"
            else:
                output += f"STDOUT: {result.stdout}\n"
                output += f"STDERR: {result.stderr}\n"
            return output

        except Exception as e:
            return f"Error: executing Python file:{e}"
        
    except Exception as e:
        return (f"Error: {e}")