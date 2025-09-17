import os

from google.genai import types

from functions.config import limit as l

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file inside the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the file to read, starting from the working directory.",
            ),
        },
        required=["file_path"],
    ),
)


def get_file_content(working_directory, file_path):
    try:
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        abs_working_directory_path = os.path.abspath(working_directory)
        if not abs_file_path.startswith(abs_working_directory_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(abs_file_path, "r") as f:
            file_content_as_string = f.read(l)

        if len(file_content_as_string) == l:
            file_content_as_string += (
                f'[...File "{file_path}" truncated at 10000 characters]'
            )
        return file_content_as_string

    except Exception as e:
        return f"Error: {e}"
