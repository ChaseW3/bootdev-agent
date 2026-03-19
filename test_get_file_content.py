from functions.get_file_content import get_file_content

test_lorum = get_file_content("calculator", "test_lorum.txt")
test_lorum_len = len(test_lorum)
test_lorum_end = test_lorum[:-1]
print(f"Length of lorum file content: {test_lorum_len} characters")
print(f"Last 100 characters of lorum file content:\n{test_lorum_end}")

test1 = get_file_content("calculator", "main.py")
test2 = get_file_content("calculator", "pkg/calculator.py")
test3 = get_file_content("calculator", "/bin/cat") 
test4 = get_file_content("calculator", "pkg/does_not_exist.py")

print(test1)
print(test2)
print(test3)
print(test4)