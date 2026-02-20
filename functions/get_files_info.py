import os

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if valid_target_dir == False:
            return f'Error: Cannot list "{target_dir}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir) == False:
            return f'Error: "{target_dir}" is not a directory'

        response = ""
        contents = os.listdir(target_dir)
        for item in contents:
            item_path = os.path.join(target_dir, item)
            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path)
            response += f"{item}: file_size={size} bytes is_dir={is_dir}\n"

        return response
    except Exception as e:
        return f"Error: {e}"