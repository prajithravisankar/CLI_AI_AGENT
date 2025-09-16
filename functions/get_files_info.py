import os


def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        full_path_cleaned = os.path.abspath(full_path)

        working_directory_cleaned = os.path.abspath(working_directory)
        common = os.path.commonpath([full_path_cleaned, working_directory_cleaned])
        if common != working_directory_cleaned:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        is_directory = os.path.isdir(full_path_cleaned)
        if not is_directory:
            return f'Error: "{directory}" is not a directory'

        info = []
        for item in os.listdir(full_path_cleaned):
            item_path = os.path.join(full_path_cleaned, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            info.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")

        result = "\n".join(info)
        return result

    except Exception as e:
        return f"Error: {e}"
