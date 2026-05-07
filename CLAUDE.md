# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python data visualization project that generates sample sales data and creates three types of charts (line, bar, pie) using matplotlib and pandas. The project is documented in Chinese.

## Setup and Execution

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the visualization script:
```bash
python visualization.py
```

## Output Files

The script generates:
- `data.xlsx` - Excel file with two sheets: 月度数据 (monthly data) and 类别数据 (category data)
- `line_chart.png` - Line chart showing sales and profit trends
- `bar_chart.png` - Bar chart comparing monthly sales
- `pie_chart.png` - Pie chart showing sales distribution by category

## Technical Notes

- Chinese font support is configured using SimHei (`plt.rcParams['font.sans-serif'] = ['SimHei']`)
- All charts are saved at 300 DPI with tight bounding boxes
- Sample data is generated using numpy with seed 42 for reproducibility
- Excel export uses openpyxl engine
