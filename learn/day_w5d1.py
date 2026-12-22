"""默写热身：read_text（12.21 周一，第 5 周第 1 天）。

第 1 周你默过一次，两处错：`except FileNotFoundError:` 后面没写 return/pass；
编码兜底写成了"打开文件时就决定"。

题面：
    读一个文本文件，尽量读出来 → 返回 str；读不出来 → 返回 ""。

    规则：
        1. 先按 utf-8 打开并读
        2. 读失败（编码不对）就按 gbk 再读一次
        3. 文件不存在，或者两种编码都失败 → 返回 ""

    注意区分两种失败：
        FileNotFoundError → 文件根本没有，没有必要再试第二个编码
        UnicodeDecodeError → 文件在，但字节和编码对不上，值得换一个编码再试

要求：
    1. 用 `with open(...) as f`，encoding 显式写。
    2. 两次 try 分开写清楚，不要一个 try 里塞两种编码。
    3. 每条退出路径都有明确返回值（不留裸 except、不要 pass 到底）。

自测（已写好，别改）：
    sample.log     → 能读到 "boot sequence started"
    sample_gbk.log → 能读到中文 "系统自检完成"
    不存在的文件    → ""
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))


def read_text(path):
    try:
        with open(path,"r",encoding="utf-8") as f:
            try:
                return f.read()
            except UnicodeDecodeError:
                pass
    except FileNotFoundError:
        return ""

    try:
        with open(path,"r",encoding="gbk") as f:
            return f.read()
    except (UnicodeDecodeError,FileNotFoundError):
        return ""


if __name__ == "__main__":
    print("utf-8 文件：", read_text(str(ROOT / "tools" / "sample.log"))[:40], "...")
    print("gbk 文件：", read_text(str(ROOT / "tools" / "sample_gbk.log"))[:40], "...")
    print("不存在：", repr(read_text(str(ROOT / "tools" / "no_such_file.log"))))

    assert "boot sequence started" in read_text(str(ROOT / "tools" / "sample.log"))
    assert "系统自检完成" in read_text(str(ROOT / "tools" / "sample_gbk.log"))
    assert read_text(str(ROOT / "tools" / "no_such_file.log")) == ""
    print("\n三条断言都过。")
