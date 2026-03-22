import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
  working_directory_abs = os.path.abspath(working_directory)

  target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))

  valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
  if not valid_target_file:
    return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
  
  is_file = os.path.isfile(target_file)
  if not is_file:
    return f'Error: "{file_path}" does not exist or is not a regular file'
  
  ends_with_py = target_file.endswith('.py')
  if not ends_with_py:
    return f'Error: "{file_path}" is not a Python file'
  
  command = ["python", target_file]

  if args:
    command.append(args)
  try:
    exit_code = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_directory_abs)

    if exit_code.returncode != 0:
      return f"Process exited with code {exit_code.returncode}"
    elif exit_code.stdout and exit_code.stderr:
      return "No output produced"
    else:
      return f"STDOUT: {exit_code.stdout}\nSTDERR: {exit_code.stderr}"
  except Exception as e:
    return f"Error: executing Python file: {e}"