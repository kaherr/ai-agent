from functions.get_files_info import get_files_info

test_1 = print(get_files_info("calculator", "."))
test_2 = print(get_files_info("calculator", "pkg"))
test_3 = print(get_files_info("calculator", "/bin"))
test_4 = print(get_files_info("calculator", "../"))