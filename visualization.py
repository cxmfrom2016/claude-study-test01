# -*- coding: utf-8 -*-
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

def generate_sales_data(seed=42):
    """生成模拟销售数据"""
    np.random.seed(seed)
    months = ['1月', '2月', '3月', '4月', '5月', '6月']
    sales = np.random.randint(100, 500, 6)
    profit = np.random.randint(50, 200, 6)
    categories = ['电子产品', '服装', '食品', '图书']
    category_sales = np.random.randint(500, 2000, 4)
    
    df_monthly = pd.DataFrame({
        '月份': months,
        '销售额': sales,
        '利润': profit
    })
    
    df_category = pd.DataFrame({
        '类别': categories,
        '销售额': category_sales
    })
    
    return df_monthly, df_category

def export_to_excel(df_monthly, df_category, filename='data.xlsx'):
    """导出数据到Excel文件"""
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df_monthly.to_excel(writer, sheet_name='月度数据', index=False)
        df_category.to_excel(writer, sheet_name='类别数据', index=False)

def plot_line_chart(df_monthly, filename='line_chart.png'):
    """绘制折线图 - 销售额和利润趋势"""
    plt.figure(figsize=(10, 6))
    plt.plot(df_monthly['月份'], df_monthly['销售额'], marker='o', label='销售额')
    plt.plot(df_monthly['月份'], df_monthly['利润'], marker='s', label='利润')
    plt.title('月度销售额和利润趋势', fontsize=16)
    plt.xlabel('月份', fontsize=12)
    plt.ylabel('金额', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()

def plot_bar_chart(df_monthly, filename='bar_chart.png'):
    """绘制柱状图 - 月度销售额对比"""
    plt.figure(figsize=(10, 6))
    plt.bar(df_monthly['月份'], df_monthly['销售额'], color='steelblue')
    plt.title('月度销售额对比', fontsize=16)
    plt.xlabel('月份', fontsize=12)
    plt.ylabel('销售额', fontsize=12)
    for i, v in enumerate(df_monthly['销售额']):
        plt.text(i, v + 10, str(v), ha='center')
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()

def plot_pie_chart(df_category, filename='pie_chart.png'):
    """绘制饼图 - 各类别销售占比"""
    plt.figure(figsize=(8, 8))
    plt.pie(df_category['销售额'], labels=df_category['类别'], autopct='%1.1f%%', startangle=90)
    plt.title('各类别销售占比', fontsize=16)
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    # 生成模拟数据
    df_monthly, df_category = generate_sales_data()
    
    # 导出数据到Excel文件
    export_to_excel(df_monthly, df_category)
    print('数据已导出到 data.xlsx')
    
    # 绘制图表
    plot_line_chart(df_monthly)
    plot_bar_chart(df_monthly)
    plot_pie_chart(df_category)
    
    print('所有图表已保存：')
    print('- line_chart.png (折线图)')
    print('- bar_chart.png (柱状图)')
    print('- pie_chart.png (饼图)')
