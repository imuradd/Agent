from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python import run_python_file

print("Result for run_python_file:")
print(run_python_file(working_directory="./calculator", file_path="tests.py"))
print("\n---")

print("Result for get_file_content:")
print(get_file_content(working_directory="./calculator", file_path="lorem.txt"))
print("\n---")

print("Result for get_files_info:")
print(get_files_info(working_directory="./calculator"))
print("\n---")

print("Result for write_file:")
print(write_file(working_directory="./calculator", file_path="test.txt", content="hello"))
print("\n---")