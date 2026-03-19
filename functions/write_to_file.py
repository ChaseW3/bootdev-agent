import os
def write_file(working_directory, file_path, content):
  working_directory_abs = os.path.abspath(working_directory)

  target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

  valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
  if not valid_target_file:
    return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
  
  is_dir = os.path.isdir(target_file)
  if is_dir:
    return f'Error: Cannot write to "{file_path}" as it is a directory'
  
  os.makedirs(os.path.dirname(target_file), exist_ok=True)

  with open(target_file, 'w') as f:
    f.write(content)

  return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

