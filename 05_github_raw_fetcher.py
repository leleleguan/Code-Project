#!/usr/bin/env python3
"""
GitHub Raw 数据获取器
直接从 GitHub 仓库获取 TFT 数据
教学重点：处理不同的数据结构、错误恢复
"""

import requests
import json


def try_github_sources():
    """
    尝试从多个 GitHub 仓库获取 TFT 数据

    返回: (bool, dict) - (是否成功, 数据)
    """
    print("=" * 60)
    print("🐙 GitHub TFT 数据获取器")
    print("=" * 60)

    # 可能的 GitHub 数据源
    # 这些是社区维护的 TFT 数据仓库
    sources = [
        {
            'name': 'Dlerk/tft-data',
            'url': 'https://raw.githubusercontent.com/Dlerk/tft-data/main/data/set12.json',
            'description': 'Set 12 数据'
        },
        {
            'name': 'ngx/tft-data',
            'url': 'https://raw.githubusercontent.com/ngx/tft-data/master/set12.json',
            'description': 'Set 12 数据（镜像）'
        },
    ]

    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
    }

    print("\n📍 步骤1: 尝试从 GitHub 获取数据\n")

    for source in sources:
        print(f"🔗 尝试: {source['name']}")
        print(f"   描述: {source['description']}")
        print(f"   URL: {source['url']}")

        try:
            response = requests.get(source['url'], headers=headers, timeout=10)

            if response.status_code == 200:
                print(f"   ✅ 成功！\n")

                # 解析 JSON
                data = response.json()

                # 尝试标准化数据
                standardized = standardize_data(data)

                if standardized:
                    return True, standardized
                else:
                    print(f"   ⚠️  数据标准化失败\n")

            else:
                print(f"   ❌ 失败，状态码: {response.status_code}\n")

        except Exception as e:
            print(f"   ❌ 错误: {e}\n")

    return False, None


def standardize_data(raw_data):
    """
    将不同来源的数据标准化为统一格式

    参数:
        raw_data: 原始数据

    返回: 标准化后的数据，或 None
    """
    print("📍 步骤2: 标准化数据格式")

    result = {
        'version': 'latest',
        'source': 'GitHub',
        'traits': [],
        'champions': []
    }

    # 情况1: 直接包含 traits 和 champions
    if 'traits' in raw_data and 'champions' in raw_data:
        print("   检测到标准格式")

        result['traits'] = raw_data['traits']
        result['champions'] = raw_data['champions']

    # 情况2: 数据嵌套在 sets 键下
    elif 'sets' in raw_data:
        print("   检测到嵌套格式")

        sets = raw_data['sets']
        latest_set = list(sets.values())[-1]

        if 'traits' in latest_set:
            result['traits'] = latest_set['traits']

        if 'champions' in latest_set:
            result['champions'] = latest_set['champions']

    # 情况3: 只有 champions，需要从中提取 traits
    elif 'champions' in raw_data:
        print("   检测到仅英雄格式")

        result['champions'] = raw_data['champions']

        # 从英雄中提取唯一的羁绊
        traits_set = set()
        for champ in raw_data['champions']:
            if 'traits' in champ:
                for trait in champ['traits']:
                    traits_set.add(trait)

        # 为每个羁绊创建基础条目
        for trait_name in traits_set:
            result['traits'].append({
                'name': trait_name,
                'id': trait_name.lower().replace(' ', '_'),
                'tiers': [
                    {'level': 1, 'units': 2, 'effect': '第1层'},
                    {'level': 2, 'units': 4, 'effect': '第2层'}
                ]
            })

    else:
        print("   ❌ 无法识别的数据格式")
        return None

    print(f"   ✅ 提取到 {len(result['traits'])} 个羁绊")
    print(f"   ✅ 提取到 {len(result['champions'])} 个英雄")

    return result


def save_data(data, filename='tft_real_data.json'):
    """保存数据"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print(f"\n💾 数据已保存到: {filename}")
        return True

    except Exception as e:
        print(f"\n❌ 保存失败: {e}")
        return False


def main():
    """主函数"""
    print("🎮 TFT GitHub 数据获取器\n")

    # 尝试获取数据
    success, data = try_github_sources()

    if success:
        # 保存数据
        if save_data(data):
            print("\n" + "=" * 60)
            print("✅ 数据获取完成！")
            print("=" * 60)
            print("\n💡 现在可以使用分析工具：")
            print("   python 02_load_and_analyze.py")
    else:
        print("\n" + "=" * 60)
        print("❌ 所有数据源都失败")
        print("=" * 60)
        print("\n💡 建议：")
        print("   1. 使用手动输入工具: python 04_manual_data_input.py")
        print("   2. 检查网络连接")
        print("   3. 稍后再试")


if __name__ == "__main__":
    main()
