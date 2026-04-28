import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                 type=types.Type.STRING,
                 description="Name of the file or name of the sub-directory plus file name"
            ),
            "content": types.Schema(
                 type=types.Type.STRING,
                 description="Content to be written to the file"
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if not target_dir.startswith(working_dir_abs + os.sep):
                return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)


        with open(target_dir, 'w') as file_data:
            file_data.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
         return f'Error: {e}'