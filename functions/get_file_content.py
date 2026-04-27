import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        full_file_path = os.path.join(working_dir_abs, file_path)
        if not os.path.commonpath([working_dir_abs, full_file_path]):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        

        with open(full_file_path, "r") as file_data:
            return file_data.read(MAX_CHARS)
    except Exception as e:
        return f"Error: {e}"