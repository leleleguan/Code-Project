#!/usr/bin/env python3
"""
数据加载与分析
教你如何：1. 读取本地JSON文件  2. 提取需要的数据  3. 分析羁绊组合
"""

import json  # 导入 json 库，用于读取 JSON 文件
import itertools  # 导入 itertools 库，用于排列组合


def load_json_file(filename):
    """
    从本地文件加载 JSON 数据

    参数:
        filename: 文件路径

    返回: (bool, dict) - (是否成功, 数据字典)
    """
    print("=" * 60)
    print("📍 步骤1: 加载数据文件")
    print("=" * 60)

    try:
        # 打开文件并读取
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)  # 把 JSON 字符串转换成 Python 字典

        print(f"✅ 文件加载成功: {filename}")
        return True, data

    except FileNotFoundError:
        # 文件不存在
        print(f"❌ 文件不存在: {filename}")
        return False, None
    except json.JSONDecodeError as e:
        # JSON 格式错误
        print(f"❌ JSON格式错误: {e}")
        return False, None


def show_traits_summary(data):
    """
    显示羁绊数据摘要

    参数:
        data: 完整的数据字典
    """
    print("\n" + "=" * 60)
    print("📍 步骤2: 显示羁绊数据")
    print("=" * 60)

    # 从数据中提取羁绊列表
    traits = data.get("traits", [])

    print(f"\n📊 共有 {len(traits)} 个羁绊:\n")

    # 遍历每个羁绊，显示信息
    for trait in traits:
        name = trait.get("name", "未知")
        tiers = trait.get("tiers", [])

        # 获取所需人口数
        unit_counts = [t["units"] for t in tiers]

        print(f"  🏷️  {name:12s} - 需要人口: {unit_counts}")


def find_trait_combinations(data, max_population=9, num_traits=4):
    """
    找出所有可能的羁绊组合

    思路：
        1. 从所有羁绊中，每个羁绊选择一种人口需求
        2. 挑选 4 个羁绊
        3. 检查总人口是否 <= 9

    参数:
        data: 完整的数据字典
        max_population: 最大人口限制（默认9）
        num_traits: 要选择的羁绊数量（默认4）

    返回: 符合条件的组合列表
    """
    print("\n" + "=" * 60)
    print("📍 步骤3: 计算羁绊组合")
    print("=" * 60)

    traits = data.get("traits", [])
    print(f"📊 总羁绊数: {len(traits)}")
    print(f"👥 人口限制: {max_population}")
    print(f"🎯 选择羁绊数: {num_traits}")

    valid_combinations = []  # 存储所有符合条件的组合

    # 从所有羁绊中选出 num_traits 个（组合）
    trait_combinations = itertools.combinations(traits, num_traits)

    print(f"\n🔍 正在检查所有组合...")

    # 遍历每个羁绊组合
    for combo in trait_combinations:
        # 对于每个组合，尝试各种人口配置
        if check_combo_possible(combo, max_population):
            valid_combinations.append(combo)

    print(f"✅ 找到 {len(valid_combinations)} 个符合条件的组合！\n")

    return valid_combinations


def check_combo_possible(trait_combo, max_population):
    """
    检查一个羁绊组合是否可能激活

    思路：对于每个羁绊，选择最小人口需求，检查总和是否 <= max_population

    参数:
        trait_combo: 羁绊组合列表
        max_population: 最大人口

    返回: 是否可能
    """
    # 计算这个组合所需的最小人口
    # 策略：每个羁绊都选择第一层（最少人口）
    total_population = 0

    for trait in trait_combo:
        tiers = trait.get("tiers", [])
        if tiers:
            # 取第一层的人口数（最小）
            min_units = tiers[0]["units"]
            total_population += min_units

    return total_population <= max_population


def display_combinations(combinations, limit=10):
    """
    显示羁绊组合

    参数:
        combinations: 组合列表
        limit: 最多显示多少个
    """
    print("=" * 60)
    print("📍 步骤4: 显示组合结果")
    print("=" * 60)

    if not combinations:
        print("❌ 没有找到符合条件的组合")
        return

    # 只显示前 limit 个组合
    display_count = min(len(combinations), limit)

    for i, combo in enumerate(combinations[:display_count], 1):
        print(f"\n【组合 {i}】")

        # 计算总人口
        total = 0
        for trait in combo:
            name = trait.get("name", "未知")
            tiers = trait.get("tiers", [])
            min_units = tiers[0]["units"] if tiers else 0

            print(f"  - {name:12s} (需要 {min_units} 人)")
            total += min_units

        print(f"  总计: {total} 人口")

    if len(combinations) > limit:
        print(f"\n... 还有 {len(combinations) - limit} 个组合未显示")


def main():
    """主函数"""
    print("🎮 TFT 羁绊组合分析工具")
    print("=" * 60)

    # 步骤1: 加载数据（优先使用完整数据）
    filename = "tft_complete_data.json"
    success, data = load_json_file(filename)

    if not success:
        # 如果完整数据不存在，尝试示例数据
        print("⚠️  完整数据不存在，尝试示例数据...")
        filename = "tft_sample_data.json"
        success, data = load_json_file(filename)

    if not success:
        print("\n❌ 请确保至少有一个数据文件存在")
        print("   - tft_complete_data.json（推荐）")
        print("   - tft_sample_data.json（示例）")
        return

    # 步骤2: 显示羁绊摘要
    show_traits_summary(data)

    # 步骤3: 计算组合
    combinations = find_trait_combinations(
        data,
        max_population=9,  # 9人口
        num_traits=4       # 4羁绊
    )

    # 步骤4: 显示结果
    display_combinations(combinations, limit=20)

    print("\n" + "=" * 60)
    print("✅ 分析完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
