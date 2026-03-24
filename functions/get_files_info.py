import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
  working_dir_abs = os.path.abspath(working_directory)
  
  target_dir = os.path.normpath(os.path.join(working_dir_abs, directory)) 
    
  target_dir_contents = ""

  if directory == ".":
    target_dir_contents += f"Result for current directory:\n"
  else:
    target_dir_contents += f"Result for '{directory}' directory:\n"

  valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
  if not valid_target_dir:
    return f'{target_dir_contents}    Error: Cannot list "{directory}" as it is outside the permitted working directory'
  
  check_if_directory = os.path.isdir(target_dir)
  if not check_if_directory:
    return f'{target_dir_contents}    Error: "{directory}" is not a directory'

  for item in os.listdir(target_dir):
    item_size = os.path.getsize(os.path.join(target_dir, item))
    item_is_dir = os.path.isdir(os.path.join(target_dir, item))

    target_dir_contents += f"- {item}: file_size={item_size} bytes, is_dir={item_is_dir}\n"

  return target_dir_contents

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "working_directory": types.Schema(
              type=types.Type.STRING,
              description="Directory path to list files from, relative to the working directory",
            ),
        },
    ),
)