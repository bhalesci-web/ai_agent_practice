import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Provides the content of a file. The maximum characters read is currently 10,000",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file for the function to determine the path.",
            ),
        },
        required=["file_path"]
    ),
)

MAX_CHARS = 10000

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        #Gets the path to the working directory based on current directory
        working_dir_abs = os.path.abspath(working_directory)
        #Gets full path to file
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        

        print(f'Success: "{file_path}" is within the working directory')
        
        try:
            with open(target_file, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                # After reading the first MAX_CHARS...
                if f.read(1):
                    file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
        except Exception as e:
            return f"Error: {e}"
        
    except Exception as e:
        return (f"Error: {e}")