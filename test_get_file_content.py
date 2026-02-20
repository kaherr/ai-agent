from functions.get_file_content import get_file_content

test_1 = print(get_file_content("calculator", "lorem.txt"))
test_2 = print(get_file_content("calculator", "main.py"))
test_3 = print(get_file_content("calculator", "pkg/calculator.py"))
test_4 = print(get_file_content("calculator", "/bin/cat"))
test_5 = print(get_file_content("calculator", "pkg/does_not_exist.py"))