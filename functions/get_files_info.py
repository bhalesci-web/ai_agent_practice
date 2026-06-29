import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["directory"]
    ),
)

def get_files_info(working_directory: str, directory: str = ".") -> str:
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        dir_contents = []

        if valid_target_dir == True:
            print(f'Success: "{directory}" is within the working directory')
            try:
                for entry in os.listdir(target_dir):
                    file_path = os.path.join(target_dir, entry)
                    dir_contents.append(f"- {entry}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}")
                result = "\n".join(dir_contents)
                return result
            except Exception as e:
                return f"Error: {e}"
        else: 
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as e:
        return f"Error: {e}"