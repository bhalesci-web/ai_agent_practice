import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Function to add content to a file. The content, passed as an arguement, will replace the current text in the file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file where the content is to be added or used to overwrite the current content.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content, or text, to be added to the file, where the file is the file_path."
            )
        },
        required=["file_path", "content"]
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    
    try:
        #Gets the path to the working directory based on current directory
        working_dir_abs = os.path.abspath(working_directory)
        #Gets full path to file
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file) == True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        
        try:
            with open(target_file, "w") as f:
                f.write(content)
                f.close()
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except Exception as e:
            return f"Error: {e}"
        
    except Exception as e:
        return (f"Error: {e}")