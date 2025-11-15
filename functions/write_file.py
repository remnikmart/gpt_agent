from config.strings import ERR_WRITE_ACCESS_DENIED, MSG_SUCC_WROTE
from functions.common import get_abs_allowed_path


def write_file(working_directory, file_path, content):
    if not (full_file_name := get_abs_allowed_path(working_directory, file_path)):
        return ERR_WRITE_ACCESS_DENIED.format(file_path)
    try:
        with open(full_file_name, 'w') as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"
    return MSG_SUCC_WROTE.format(file_path, len(content))