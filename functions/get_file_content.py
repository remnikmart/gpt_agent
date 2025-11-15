import os
import os.path as op

from config.consts import FILE_LEN_LIMIT
from config.strings import ERR_READ_ACCESS_DENIED, ERR_FILE_NOT_FOUND, MSG_FILE_TRUNCATED
from functions.common import get_abs_allowed_path


def get_file_content(working_directory, file_path):
    if not (full_file_name := get_abs_allowed_path(working_directory, file_path)):
        return ERR_READ_ACCESS_DENIED.format(file_path)
    if not op.isfile(full_file_name):
        return ERR_FILE_NOT_FOUND.format(file_path)
    try:
        with open(full_file_name) as f:
            content = f.read()
            if len(content) > FILE_LEN_LIMIT:
                content = (content[:FILE_LEN_LIMIT] +
                           MSG_FILE_TRUNCATED.format(file_path, FILE_LEN_LIMIT))
    except Exception as e:
        return f"Error: {e}"
    return content