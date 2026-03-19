import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
  working_dir_abs = os.path.abspath(working_directory)
  
  target_file = os.path.normpath(os.path.join(working_dir_abs, file_path)) 
  print(target_file)

  valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
  if not valid_target_file:
    return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
  
  check_if_file = os.path.isfile(target_file)
  if not check_if_file:
    return f'Error: File not found or is not a regular file: "{file_path}"'

  with open(target_file, 'r') as f:
    content = f.read(MAX_CHARS)

    if f.read(MAX_CHARS + 1):
      content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    print(content)

  return content