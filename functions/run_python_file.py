import os.path as op
import subprocess
from pathlib import Path

from config.consts import EXEC_TIMEOUT_SEC
from config.strings import ERR_EXEC_ACCESS_DENIED, ERR_EXEC_EXCEPTION, \
    ERR_FILE_JUST_NOT_FOUND, ERR_IS_NOT_EXECUTABLE
from functions.common import get_abs_allowed_path


def exec_python_file(file_path, args, cwd):
    file_path = Path(file_path)
    command = ["python", str(file_path)] + args
    result = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=cwd,
        timeout=EXEC_TIMEOUT_SEC,
        text=True
    )
    return result


def format_process_output(proc):
    parts = []
    if proc.stdout:
        parts.append(f"STDOUT:\n{proc.stdout}")
    if proc.stderr:
        parts.append(f"STDERR:\n{proc.stderr}")
    if proc.returncode != 0:
        parts.append(f"Process exited with code {proc.returncode}")
    if not parts:
        return "No output produced."
    return "\n".join(parts)


def run_python_file(working_directory, file_path, args=[]):
    if not (full_file_name := get_abs_allowed_path(working_directory, file_path)):
        return ERR_EXEC_ACCESS_DENIED.format(file_path)
    if not op.isfile(full_file_name):
        return ERR_FILE_JUST_NOT_FOUND.format(file_path)
    if not file_path.endswith(".py"):
        return ERR_IS_NOT_EXECUTABLE.format(file_path)
    try:
        return format_process_output(
            exec_python_file(full_file_name, args, working_directory))
    except Exception as e:
        return ERR_EXEC_EXCEPTION.format(e)
