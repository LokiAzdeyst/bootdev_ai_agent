import os, subprocess
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of the file or name of the sub-directory plus file name",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        full_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if not full_file_path.startswith(working_dir_abs + os.sep):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ['python', full_file_path]
        if args:
            command.extend(args)

        completed_process = subprocess.run(command, capture_output=True,text=True, cwd=working_dir_abs, timeout=30)
        output = ''

        if completed_process.returncode != 0:
            return f'"Process exited with code {completed_process.returncode}'
        if not completed_process.stderr and not completed_process.stdout:
            output += "No output produced"
        else:
            if completed_process.stderr:
                output += f'STDERR: {completed_process.stderr}'
            if completed_process.stdout:
                output += f'STDOUT: {completed_process.stdout}'
        return output
    except Exception as e:
        return f'Error: executing Python file: {e}'