#!/usr/bin/env python3
"""
主程序入口
这是一个示例 Python 程序，展示基本用法
"""

def greet(name):
    """问候函数"""
    return f"你好, {name}!"

def main():
    """主函数"""
    print("=" * 50)
    print("欢迎使用 Python 项目")
    print("=" * 50)

    # 示例1: 基本输出
    name = "开发者"
    print(greet(name))

    # 示例2: 列表操作
    fruits = ["苹果", "香蕉", "橙子"]
    print("\n水果列表:")
    for fruit in fruits:
        print(f"  - {fruit}")

    # 示例3: 简单计算
    a, b = 10, 5
    print(f"\n{a} + {b} = {a + b}")
    print(f"{a} × {b} = {a * b}")

    # 示例4: 用户输入
    print("\n" + "=" * 50)
    user_input = input("请输入你的名字: ")
    print(greet(user_input))
    print("=" * 50)

if __name__ == "__main__":
    main()
