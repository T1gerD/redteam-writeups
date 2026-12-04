from my_utils import str_util
from my_utils import file_util

print(str_util.str_reverse("12345"))
print(str_util.substr("abcd", 1, 2))
file_util.append_to_file("/home/t1ger/test.txt", "\n成功")
file_util.printf_file_info("/home/t1ger/test.txt")