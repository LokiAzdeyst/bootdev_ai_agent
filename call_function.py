from google.genai import types
import functions

available_functions = types.Tool(
    function_declarations=[
        functions.get_file_content.schema_get_files_info,
        functions.get_files_info.schema_get_files_info, 
        functions.run_python_file.schema_get_files_info, 
        functions.write_file.schema_get_files_info
    ],
)