"""默写热身：build_parser（第 4 周第 3 天，12.16 早）。

题面：
    写一个函数，创建并返回一个 argparse 解析器，声明三个命令行参数：

    1. path      —— 位置参数（必填），help 写 "日志文件路径"
    2. --top     —— 可选，type=int，默认 10，help 写 "显示前 N 条，默认 10"
    3. --level   —— 可选，choices 限定为 INFO / WARN / ERROR / DEBUG 四种，
                    默认 None（表示不过滤），help 写 "只统计某个级别"

    解析器的 description 写 "车载日志解析工具"。

要求：
    1. 函数里不许调用 parse_args()，只负责"建参数表"，不负责"读用户输入"。
    2. 三个参数用三次 add_argument。
    3. 位置参数的 name 里不能带 --。

自测（已写好，别改）：
    打印三行，分别验证默认值、--top 转成 int、--level 的默认 None。
"""

import argparse


def build_parser():
    p = argparse.ArgumentParser(description="车载日志解析工具")
    p.add_argument("path",help = "日志文件路径")
    p.add_argument("--top",type=int,default=10,help="显示前 N 条，默认 10")
    p.add_argument("--level",
                 choices=['INFO','WARN','ERROR','DEBUG'],
                 default=None,
                 help="只统计某个级别"
                 )
    return p



if __name__ == "__main__":
    p = build_parser()

    print("默认：", p.parse_args(["a.log"]))
    print("--top：", p.parse_args(["a.log", "--top", "3"]))
    print("--level：", p.parse_args(["a.log", "--level", "ERROR"]))

    # 下面这行应报错退出（choices 拦住了非法值），属正常
    print("\n--- 非法 level 应该被拦住 ---")
    p.parse_args(["a.log", "--level", "FATAL"])
