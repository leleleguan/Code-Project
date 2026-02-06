
#!/usr/bin/env python3
"""
基础爬虫 - 获取 TFT 数据
这是第一个教学文件，教你如何从网络获取数据
"""

import requests  # 导入 requests 库，用于发送HTTP请求


def fetch_tft_data():
    """
    获取 TFT 最新版本数据

    返回: (bool, dict) - (是否成功, 数据字典)
    """

    # 步骤1: 定义 API 地址
    # Data Dragon 是 Riot 的官方数据源
    base_url = "https://ddragon.leagueoflegends.com"
    version_url = f"{base_url}/api/versions.json"

    print("=" * 60)
    print("📍 步骤1: 获取最新版本号")
    print("=" * 60)

    try:
        # 步骤2: 发送请求获取版本列表
        print(f"🔗 请求地址: {version_url}")
        response = requests.get(version_url)

        # 步骤3: 检查请求是否成功
        # HTTP 状态码 200 表示成功
        if response.status_code == 200:
            print("✅ 请求成功！")
        else:
            print(f"❌ 请求失败，状态码: {response.status_code}")
            return False, None

        # 步骤4: 解析 JSON 数据
        versions = response.json()
        latest_version = versions[0]  # 第一个是最新版本
        print(f"📦 最新版本: {latest_version}")

        # 步骤5: 获取 TFT 数据
        print("\n" + "=" * 60)
        print("📍 步骤2: 获取 TFT 数据")
        print("=" * 60)

        # TFT 数据的 URL 格式
        tft_url = f"{base_url}/cdn/{latest_version}/data/zh_CN/tft/set12-champions.json"

        print(f"🔗 TFT数据地址: {tft_url}")
        response = requests.get(tft_url)

        if response.status_code == 200:
            print("✅ TFT数据获取成功！")
            data = response.json()
            return True, data
        else:
            print(f"❌ TFT数据获取失败，状态码: {response.status_code}")
            return False, None

    except requests.exceptions.RequestException as e:
        # 捕获网络请求异常
        print(f"❌ 网络请求出错: {e}")
        return False, None


def save_to_json(data, filename):
    """
    保存数据到 JSON 文件

    参数:
        data: 要保存的数据
        filename: 文件名
    """
    import json  # 导入 json 库，用于处理 JSON 格式

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            # indent=2 让 JSON 格式化显示，方便阅读
            # ensure_ascii=False 支持中文
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"💾 数据已保存到: {filename}")
        return True
    except Exception as e:
        print(f"❌ 保存文件失败: {e}")
        return False


def main():
    """主函数"""
    print("🎮 TFT 数据爬取工具")
    print("=" * 60)

    # 获取数据
    success, data = fetch_tft_data()

    if success:
        print(f"\n📊 数据预览:")
        print(f"   - 数据类型: {type(data)}")
        print(f"   - 键的列表: {list(data.keys())[:5]}...")  # 只显示前5个键

        # 保存数据
        filename = "tft_raw_data.json"
        if save_to_json(data, filename):
            print("\n✅ 任务完成！")
    else:
        print("\n❌ 数据获取失败")


if __name__ == "__main__":
    main()
