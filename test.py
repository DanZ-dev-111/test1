#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试程序 - test.py
仅用于验证Python环境运行、基础语法和简单功能演示
无实际业务逻辑，纯测试用途
"""


def print_test_info():
    """打印测试程序基本信息"""
    print("=" * 40)
    print("🎯 Python 测试程序启动")
    print("项目用途：验证Python环境可用性 & 基础语法演示")
    print("运行状态：正常执行中")
    print("=" * 40)


def simple_calculation(a: int, b: int) -> tuple:
    """简单计算演示：返回两数的加、减、乘、除结果"""
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    # 处理除法除数为0的情况
    division = a / b if b != 0 else "除数不能为0"
    return addition, subtraction, multiplication, division


def list_operation_demo():
    """列表操作演示：遍历、过滤、排序"""
    numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    print(f"\n原始列表：{numbers}")

    # 去重
    unique_numbers = list(set(numbers))
    print(f"去重后：{unique_numbers}")

    # 排序
    sorted_numbers = sorted(unique_numbers, reverse=True)
    print(f"降序排序后：{sorted_numbers}")

    # 过滤偶数
    even_numbers = [num for num in sorted_numbers if num % 2 == 0]
    print(f"过滤后的偶数：{even_numbers}")


if __name__ == "__main__":
    # 执行测试逻辑
    print_test_info()

    # 测试计算功能
    num1, num2 = 10, 3
    add, sub, mul, div = simple_calculation(num1, num2)
    print(f"\n【计算测试】{num1} 和 {num2} 的运算结果：")
    print(f"加法：{add} | 减法：{sub} | 乘法：{mul} | 除法：{div}")

    # 测试列表操作
    print("\n【列表操作演示】")
    list_operation_demo()

    # 测试完成
    print("\n✅ 所有测试演示执行完毕！")