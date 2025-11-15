from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file

STEP = 4

if STEP == 1:
    for rel_path in (".", "pkg", "/bin", "../"):
        print(f"Result for {'current' if rel_path == '.' else rel_path} directory:")
        print(get_files_info("calculator", rel_path))
if STEP == 2:
    for file_name in ("main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"):
        print(f"Result for {file_name} file:")
        print(get_file_content("calculator", file_name))
if STEP == 3:
    for file_name, content in (
        ("lorem.txt", "wait, this isn't lorem ipsum"),
        ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("/tmp/temp.txt", "this should not be allowed")
    ):
        print(write_file("calculator", file_name, content))
if STEP == 4:
    for file_name, args in (
        ("main.py", []),
        ("main.py", ["3 + 5"]),
        ("tests.py", []),
        ("../main.py", []),
        ("nonexistent.py", []),
        ("lorem.txt", []),
    ):
        print(run_python_file("calculator", file_name, args))
