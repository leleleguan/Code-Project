#!/usr/bin/env python3
"""
Flask Web 应用 - TFT 羁绊分析工具
教学重点：路由、模板、表单处理
"""

from flask import Flask, render_template, request
import json
import itertools

# 创建 Flask 应用实例
# __name__ 是 Python 的特殊变量，代表当前模块
app = Flask(__name__)


# ============ 路由定义 ============

@app.route('/')
def index():
    """
    首页路由
    当用户访问 http://localhost:5000/ 时，执行这个函数

    返回: 渲染后的 HTML 页面
    """
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    分析路由
    处理用户提交的表单数据

    methods=['POST'] 表示只接受 POST 请求
    （表单提交通常是 POST 请求）
    """
    # 获取表单数据
    population = int(request.form.get('population', 9))
    num_traits = int(request.form.get('num_traits', 4))

    print(f"收到请求: {population}人口, {num_traits}羁绊")

    # 加载数据
    data = load_tft_data()

    if not data:
        return render_template('index.html', error="无法加载数据文件")

    # 分析组合
    combinations = find_combinations(data, population, num_traits)

    # 渲染结果页面
    return render_template(
        'result.html',
        combinations=combinations,
        population=population,
        num_traits=num_traits,
        total=len(combinations)
    )


# ============ 数据处理函数 ============

def load_tft_data():
    """
    加载 TFT 数据

    返回: 数据字典，失败返回 None
    """
    filenames = ['tft_complete_data.json', 'tft_sample_data.json']

    for filename in filenames:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            continue

    return None


def find_combinations(data, max_population, num_traits):
    """
    找出符合条件的羁绊组合

    参数:
        data: TFT 数据
        max_population: 最大人口
        num_traits: 羁绊数量

    返回: 符合条件的组合列表
    """
    traits = data.get('traits', [])
    valid_combinations = []

    # 生成所有可能的组合
    for combo in itertools.combinations(traits, num_traits):
        if check_combo(combo, max_population):
            valid_combinations.append(combo)

    return valid_combinations


def check_combo(trait_combo, max_population):
    """
    检查组合是否可能

    计算每个羁绊的最小人口需求，检查总和
    """
    total = 0
    for trait in trait_combo:
        tiers = trait.get('tiers', [])
        if tiers:
            total += tiers[0]['units']

    return total <= max_population


# ============ 启动服务器 ============

if __name__ == '__main__':
    # run() 启动开发服务器
    # debug=True 启用调试模式（代码改动自动重启，错误显示详细信息）
    print("🌐 启动 Flask 服务器...")
    print("📍 访问地址: http://localhost:5000")
    print("💡 按 Ctrl+C 停止服务器")

    app.run(debug=True, host='0.0.0.0', port=5000)
