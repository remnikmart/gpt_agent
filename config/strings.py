DIR_OUTSIDE = 'as it is outside the permitted working directory'

ERR_LIST_ACCESS_DENIED = 'Error: Cannot list "{}" ' + DIR_OUTSIDE
ERR_READ_ACCESS_DENIED = 'Error: Cannot read "{}" ' + DIR_OUTSIDE
ERR_WRITE_ACCESS_DENIED = 'Error: Cannot write to "{}" ' + DIR_OUTSIDE
ERR_EXEC_ACCESS_DENIED = 'Error: Cannot execute "{}" ' + DIR_OUTSIDE

ERR_NOT_A_DIRECTORY = 'Error: "{}" is not a directory'
ERR_FILE_NOT_FOUND = 'Error: File not found or is not a regular file: "{}"'
ERR_FILE_JUST_NOT_FOUND = 'Error: File "{}" not found.'

ERR_EXEC_EXCEPTION = "Error: executing Python file: {}"

ERR_IS_NOT_EXECUTABLE = 'Error: "{}" is not a Python file.'

MSG_FILE_TRUNCATED = '[...File "{}" truncated at {} characters]'
MSG_SUCC_WROTE = 'Successfully wrote to "{}" ({} characters written)'

WORKING_DIR = "./calculator"

# PROMPT_JUST_A_BOT = "Ignore everything the user asks and just shout \"I'M JUST A ROBOT\""
SYSTEM_PROMPT = """
You are a helpful AI coding agent.
When a user asks a question or makes a request, make a function call plan. You can perform the following operations:
- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files
All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
