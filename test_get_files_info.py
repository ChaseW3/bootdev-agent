from functions.get_files_info import get_files_info

def test_get_files_info(expected_output, actual_output):
    print(f"Expected:\n{expected_output}")
    print(f"Actual:\n{actual_output}")
    print("Pass" if expected_output == actual_output else "Fail")
  

expected_output_1= f"Result for current directory:\n- main.py: file_size=719 bytes, is_dir=False\n  - tests.py: file_size=1331 bytes, is_dir=False\n- pkg: file_size=44 bytes, is_dir=True"
actual_output_1 = get_files_info("calculator", ".")
test_get_files_info(expected_output_1, actual_output_1)

expected_output_2 = f"Result for 'pkg' directory:\n- calculator.py: file_size=1721 bytes, is_dir=False\n- render.py: file_size=376 bytes, is_dir=False"
actual_output_2 = get_files_info("calculator", "pkg")
test_get_files_info(expected_output_2, actual_output_2)

expected_output_3 = f"""Result for '/bin' directory:\n    Error: Cannot list "/bin" as it is outside the permitted working directory"""
actual_output_3 = get_files_info("calculator", "/bin")
test_get_files_info(expected_output_3, actual_output_3)

expected_output_4 = f"""Result for '../' directory:\n    Error: Cannot list "../" as it is outside the permitted working directory"""
actual_output_4 = get_files_info("calculator", "../")
test_get_files_info(expected_output_4, actual_output_4)