from functions.run_python_file import run_python_file

test_1 = print(run_python_file("calculator", "main.py"))
test_2 = print(run_python_file("calculator", "main.py", ["3 + 5"]))
test_3 = print(run_python_file("calculator", "tests.py"))
test_4 = print(run_python_file("calculator", "../main.py"))
test_5 = print(run_python_file("calculator", "nonexistent.py"))
test_6 = print(run_python_file("calculator", "lorem.txt"))