import functools as ft
import os
import os.path as op


mapListdir = lambda dir: map(
    ft.partial(op.join, dir), 
    os.listdir(dir))


def get_abs_path(working_directory, directory):
    return os.path.realpath(os.path.join(working_directory, directory))


def is_path_in_working_directory(working_directory, path):
    return f"{path}{os.sep}".startswith(
        os.path.realpath(working_directory) + os.sep)


def get_abs_allowed_path(working_directory, path):
    full_path = get_abs_path(working_directory, path)
    if not is_path_in_working_directory(working_directory, full_path): return
    return full_path
