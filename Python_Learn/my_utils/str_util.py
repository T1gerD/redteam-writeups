def str_reverse(s):
    """
    功能：将字符串进行反转
    :param s:反转前的字符串
    :return: 反转后的字符串
    """
    re = s[::-1]
    return re

def substr(s, x, y):
    """
    依据x和y两个下标将字符串截取
    :param s: 原字符串
    :param x: 起始下标
    :param y: 终止下标
    :return: 截取后的下标
    """
    new_s = s[x:y+1]
    return new_s

if __name__ == '__main__':
    print(str_reverse("测试反转"))
    print(substr("12345", 0, 3))