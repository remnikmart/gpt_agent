from genericpath import isdir
import os
import os.path as op

from config.strings import ERR_LIST_ACCESS_DENIED, ERR_NOT_A_DIRECTORY
from functions.common import get_abs_allowed_path, mapListdir


def describe_path(path):
    is_dir = op.isdir(path)
    size = op.getsize(path) if not is_dir else 0
    name = op.basename(path)
    return f"- {name}: file_size={size} bytes, is_dir={is_dir}"


def get_files_info(working_directory, directory="."):
    if not (full_path := get_abs_allowed_path(working_directory, directory)):
        return ERR_LIST_ACCESS_DENIED.format(directory)
    if not op.isdir(full_path): return ERR_NOT_A_DIRECTORY.format(directory)
    return "\n".join(describe_path(fn) for fn in mapListdir(full_path))
