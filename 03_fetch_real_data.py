#!/usr/bin/env python3
"""
真实数据爬虫 - 从 Community Dragon 获取 TFT 数据
教学重点：添加请求头、错误处理、数据清洗
"""

import requests
import json


def fetch_tft_real_data():
    """
    从 Community Dragon 获取真实的 TFT 数据

    返回: (bool, dict) - (是否成功, 数据字典)
    """
    print("=" * 60)
    print("🌐 TFT 真实数据爬取工具")
    print("=" * 60)

    # 步骤1: 定义请求头（模拟浏览器）
    # 为什么需要？有些网站会检查 User-Agent，拒绝程序访问
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    }

    # Community Dragon 数据地址
    # 这是社区维护的 Riot 数据镜像，数据最新最全
    base_urls = [
        "https://communitydragon.org/latest/cdragon/tft/en_us.json",
        "https://ddragon.leagueoflegends.com/cdn/tft/set13/en_us.json",
        "https://raw.githubusercontent.com/CommunityDragon/Datasets/master/tft/en_us.json",
    ]

    print("\n📍 步骤1: 尝试从多个数据源获取数据\n")

    # 步骤2: 尝试每个 URL
    for i, url in enumerate(base_urls, 1):
        print(f"🔗 尝试数据源 {i}/{len(base_urls)}")
        print(f"   URL: {url}")

        try:
            # 发送 GET 请求，带上 headers
            response = requests.get(url, headers=headers, timeout=10)

            # 检查状态码
            if response.status_code == 200:
                print(f"   ✅ 成功！状态码: {response.status_code}")

                # 解析 JSON 数据
                data = response.json()

                # 检查数据是否有效
                if validate_data(data):
                    print(f"   ✅ 数据验证通过\n")
                    return True, data
                else:
                    print(f"   ⚠️  数据格式不符合预期\n")

            else:
                print(f"   ❌ 失败，状态码: {response.status_code}\n")

        except requests.exceptions.Timeout:
            print(f"   ⏱️  请求超时\n")

        except requests.exceptions.ConnectionError:
            print(f"   🔌 连接错误\n")

        except json.JSONDecodeError:
            print(f"   📝 JSON 解析失败\n")

        except Exception as e:
            print(f"   ❌ 未知错误: {e}\n")

    print("❌ 所有数据源都尝试失败")
    return False, None


def validate_data(data):
    """
    验证数据是否有效

    检查点：
    1. 数据是字典类型
    2. 包含 sets 或者 champions 等关键字段

    参数:
        data: 待验证的数据

    返回: bool - 是否有效
    """
    # 基础检查：必须是字典
    if not isinstance(data, dict):
        return False

    # 检查是否有这些键中的至少一个
    # 不同数据源的结构可能不同
    valid_keys = ['sets', 'champions', 'traits', 'items']

    for key in valid_keys:
        if key in data:
            return True

    return False


def extract_traits_and_champions(raw_data):
    """
    从原始数据中提取羁绊和英雄信息

    参数:
        raw_data: 原始数据（可能结构复杂）

    返回: (traits_list, champions_list)
    """
    print("\n" + "=" * 60)
    print("📍 步骤2: 提取羁绊和英雄数据")
    print("=" * 60)

    traits = []
    champions = []

    # 数据源1: 如果有 sets 键
    if 'sets' in raw_data:
        print("📦 检测到 sets 结构")

        # 获取最新的 set（通常是最后一个）
        sets = raw_data['sets']

        # 找到最新的 set
        latest_set_key = list(sets.keys())[-1]
        print(f"   最新赛季: {latest_set_key}")

        set_data = sets[latest_set_key]

        # 提取羁绊
        if 'traits' in set_data:
            traits = extract_traits_from(set_data['traits'])
            print(f"   ✅ 提取到 {len(traits)} 个羁绊")

        # 提取英雄
        if 'champions' in set_data:
            champions = extract_champions_from(set_data['champions'])
            print(f"   ✅ 提取到 {len(champions)} 个英雄")

    # 数据源2: 直接在顶层
    else:
        print("📦 检测到扁平结构")

        if 'traits' in raw_data:
            traits = extract_traits_from(raw_data['traits'])
            print(f"   ✅ 提取到 {len(traits)} 个羁绊")

        if 'champions' in raw_data:
            champions = extract_champions_from(raw_data['champions'])
            print(f"   ✅ 提取到 {len(champions)} 个英雄")

    return traits, champions


def extract_traits_from(traits_data):
    """
    从羁绊原始数据中提取信息

    参数:
        traits_data: 羁绊原始数据（列表或字典）

    返回: 标准化的羁绊列表
    """
    traits = []

    # 如果是字典，转换成列表
    if isinstance(traits_data, dict):
        traits_data = list(traits_data.values())

    for trait in traits_data:
        # 提取关键信息
        trait_info = {
            'id': trait.get('id', trait.get('name', '')),
            'name': trait.get('name', trait.get('id', '未知')),
            'description': trait.get('description', ''),
        }

        # 提取层级信息（所需人口）
        tiers = []

        # 可能的字段名
        tier_keys = ['tiers', 'units', 'requirements']

        for key in tier_keys:
            if key in trait:
                tier_data = trait[key]

                # 如果是列表 [2, 4, 6]
                if isinstance(tier_data, list):
                    for i, units in enumerate(tier_data):
                        tiers.append({
                            'level': i + 1,
                            'units': units,
                            'effect': f'第{i+1}层'
                        })
                    break

        # 如果没找到 tiers，尝试其他结构
        if not tiers and 'sets' in trait:
            # 有些数据用 sets 字段
            for i, set_info in enumerate(trait['sets']):
                if isinstance(set_info, dict):
                    tiers.append({
                        'level': i + 1,
                        'units': set_info.get('min', 0),
                        'effect': set_info.get('style', '')
                    })
                elif isinstance(set_info, int):
                    tiers.append({
                        'level': i + 1,
                        'units': set_info,
                        'effect': f'第{i+1}层'
                    })

        trait_info['tiers'] = tiers
        traits.append(trait_info)

    return traits


def extract_champions_from(champions_data):
    """
    从英雄原始数据中提取信息

    参数:
        champions_data: 英雄原始数据

    返回: 标准化的英雄列表
    """
    champions = []

    # 如果是字典，转换成列表
    if isinstance(champions_data, dict):
        champions_data = list(champions_data.values())

    for champ in champions_data:
        champ_info = {
            'id': champ.get('id', champ.get('name', '')),
            'name': champ.get('name', champ.get('id', '未知')),
            'cost': champ.get('cost', champ.get('price', 0)),
            'traits': champ.get('traits', champ.get('classes', [])),
        }

        champions.append(champ_info)

    return champions


def save_clean_data(traits, champions, filename='tft_real_data.json'):
    """
    保存清洗后的数据

    参数:
        traits: 羁绊列表
        champions: 英雄列表
        filename: 文件名

    返回: bool - 是否成功
    """
    print("\n" + "=" * 60)
    print("📍 步骤3: 保存数据")
    print("=" * 60)

    # 组装最终数据
    final_data = {
        'version': 'latest',
        'source': 'Community Dragon',
        'traits': traits,
        'champions': champions,
    }

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(final_data, f, indent=2, ensure_ascii=False)

        print(f"✅ 数据已保存到: {filename}")
        print(f"   - 羁绊数量: {len(traits)}")
        print(f"   - 英雄数量: {len(champions)}")
        return True

    except Exception as e:
        print(f"❌ 保存失败: {e}")
        return False


def main():
    """主函数"""
    print("🎮 TFT 真实数据爬取工具\n")

    # 步骤1: 获取数据
    success, raw_data = fetch_tft_real_data()

    if not success:
        print("\n❌ 无法获取数据，请稍后再试")
        print("💡 提示：可能是网络问题或数据源暂时不可用")
        return

    # 步骤2: 提取数据
    traits, champions = extract_traits_and_champions(raw_data)

    if not traits and not champions:
        print("\n⚠️  未能提取到有效数据")
        print("💡 可能是数据结构发生变化，需要调整解析逻辑")
        return

    # 步骤3: 保存数据
    if save_clean_data(traits, champions):
        print("\n" + "=" * 60)
        print("✅ 真实数据获取完成！")
        print("=" * 60)
        print("\n💡 现在可以使用以下命令分析数据：")
        print("   python 02_load_and_analyze.py")


if __name__ == "__main__":
    main()
