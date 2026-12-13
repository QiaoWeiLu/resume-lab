"""默写练习：read_text（2026.12.10，周四早）。

题面：
    读文件全文。
    - 文件不存在 → 返回 ""（捕获 FileNotFoundError）
    - 先 utf-8，读失败（UnicodeDecodeError）再试 gbk
    - 两次都失败 → 返回 ""

默写时踩的两处：
    1. 第一次漏了 pass，导致 SyntaxError —— except 后面必须有语句。
    2. 第一段 except 里写成了 return " "（一个空格），不是 ""。
       因为当时把第 2、3 行验证注释掉了，只跑了 sample.log，这个错没被发现。

验证：
    read_text("tools/sample.log")       应有内容
    read_text("tools/sample_gbk.log")   应有内容，中文正常
    read_text("nope.log")               应为 ''
"""


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            try:
                return f.read()
            except UnicodeDecodeError:
                pass
    except FileNotFoundError:
        return ""

    try:
        with open(path, "r", encoding="gbk") as f:
            return f.read()
    except (UnicodeDecodeError, FileNotFoundError):
        return ""


if __name__ == "__main__":
    print(repr(read_text("tools/sample.log"))[:60])
    print(repr(read_text("tools/sample_gbk.log"))[:60])
    print(repr(read_text("nope.log")))
