#!/usr/bin/env python3
"""
手动数据输入工具
当你无法自动获取数据时，这个工具可以帮你手动构建数据文件
教学重点：字典操作、列表操作、用户交互
"""

import json


def create_trait():
    """
    创建一个羁绊

    返回: 羁绊字典
    """
    print("\n" + "─" * 50)
    print("📝 创建新羁绊")
    print("─" * 50)

    # 获取羁绊名称
    name = input("羁绊名称（例如：皮尔特沃夫）: ").strip()

    if not name:
        print("❌ 名称不能为空")
        return None

    # 获取所需人口
    print("\n请输入各层级所需人口（用空格分隔）")
    print("例如：2 4 6 表示 2人口激活第一层，4人口第二层，6人口第三层")
    print("输入示例: 2 4 6")

    units_input = input("所需人口: ").strip()

    try:
        # 解析人口输入
        # split() 按空格分割字符串
        # map(int, ...) 把字符串转成整数
        # list(...) 转成列表
        units_list = list(map(int, units_input.split()))

        if not units_list:
            print("❌ 必须至少输入一个数字")
            return None

    except ValueError:
        print("❌ 输入格式错误，请输入数字")
        return None

    # 构建羁绊字典
    tiers = []
    for i, units in enumerate(units_list):
        tier = {
            'level': i + 1,
            'units': units,
            'effect': f'第{i+1}层'
        }
        tiers.append(tier)

    trait = {
        'name': name,
        'id': name.lower(),  # 简单的 ID 生成
        'tiers': tiers
    }

    print(f"\n✅ 羁绊创建成功：{name}")
    print(f"   所需人口: {units_list}")

    return trait


def create_champion():
    """
    创建一个英雄

    返回: 英雄字典
    """
    print("\n" + "─" * 50)
    print("📝 创建新英雄")
    print("─" * 50)

    # 获取英雄名称
    name = input("英雄名称（例如：金克丝）: ").strip()

    if not name:
        print("❌ 名称不能为空")
        return None

    # 获取费用
    try:
        cost = int(input("英雄费用（1-5）: ").strip())

        if cost < 1 or cost > 5:
            print("❌ 费用必须在 1-5 之间")
            return None

    except ValueError:
        print("❌ 请输入 1-5 的数字")
        return None

    # 获取羁绊
    print("\n请输入英雄的羁绊（用空格分隔）")
    print("例如：皮尔特沃夫 祖安")
    traits_input = input("羁绊: ").strip()

    # 分割并过滤空字符串
    traits = [t for t in traits_input.split() if t]

    if not traits:
        print("⚠️  警告：英雄没有羁绊")

    # 构建英雄字典
    champion = {
        'name': name,
        'id': name.lower(),
        'cost': cost,
        'traits': traits
    }

    print(f"\n✅ 英雄创建成功：{name}")
    print(f"   费用: {cost}")
    print(f"   羁绊: {', '.join(traits) if traits else '无'}")

    return champion


def main():
    """主函数"""
    print("=" * 60)
    print("🎮 TFT 手动数据输入工具")
    print("=" * 60)
    print("\n这个工具帮助你手动构建 TFT 数据文件")
    print("适合：无法自动获取数据、或需要自定义数据的情况\n")

    traits = []
    champions = []

    while True:
        print("\n" + "=" * 60)
        print("请选择操作：")
        print("  1. 添加羁绊")
        print("  2. 添加英雄")
        print("  3. 查看当前数据")
        print("  4. 保存并退出")
        print("  5. 直接退出（不保存）")

        choice = input("\n请输入选项 (1-5): ").strip()

        # 选项 1: 添加羁绊
        if choice == '1':
            trait = create_trait()
            if trait:
                traits.append(trait)
                print(f"\n📊 当前已有 {len(traits)} 个羁绊")

        # 选项 2: 添加英雄
        elif choice == '2':
            champion = create_champion()
            if champion:
                champions.append(champion)
                print(f"\n📊 当前已有 {len(champions)} 个英雄")

        # 选项 3: 查看数据
        elif choice == '3':
            print("\n" + "=" * 60)
            print("📊 当前数据")
            print("=" * 60)

            print(f"\n羁绊 ({len(traits)} 个):")
            for i, trait in enumerate(traits, 1):
                name = trait.get('name', '未知')
                tiers = trait.get('tiers', [])
                units = [t['units'] for t in tiers]
                print(f"  {i}. {name:15s} - 人口: {units}")

            print(f"\n英雄 ({len(champions)} 个):")
            for i, champ in enumerate(champions, 1):
                name = champ.get('name', '未知')
                cost = champ.get('cost', 0)
                traits_list = champ.get('traits', [])
                print(f"  {i}. {name:10s} ({cost}费) - {', '.join(traits_list)}")

        # 选项 4: 保存并退出
        elif choice == '4':
            if not traits and not champions:
                print("\n⚠️  没有数据可保存")
                continue

            # 组装数据
            data = {
                'version': 'manual',
                'source': '手动输入',
                'traits': traits,
                'champions': champions
            }

            # 保存文件
            filename = 'tft_real_data.json'
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)

                print(f"\n✅ 数据已保存到 {filename}")
                print(f"   - 羁绊: {len(traits)} 个")
                print(f"   - 英雄: {len(champions)} 个")
                break

            except Exception as e:
                print(f"\n❌ 保存失败: {e}")

        # 选项 5: 直接退出
        elif choice == '5':
            print("\n👋 再见！")
            break

        # 无效选项
        else:
            print("\n❌ 无效选项，请输入 1-5")


if __name__ == "__main__":
    main()
