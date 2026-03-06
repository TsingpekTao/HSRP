import matplotlib.pyplot as plt
import numpy as np
import os

# 1. 原始数据与数据集名称对照
datasets = [
    "Caltech101", "Food101", "oxford_flowers", "oxford_pets", "fgvc_aircraft",
    "stanford_cars", "sun397", "ucf101", "dtd", "eurosat", "imagenet"
]

data_raw = {
    "W=1.0": {
        "base": [98.49, 90.16, 98.33, 95.30, 48.06, 82.75, 82.27, 86.73, 84.18, 95.93, 78.35],
        "novel": [95.34, 91.04, 73.66, 97.78, 34.69, 72.68, 78.49, 79.59, 63.81, 63.57, 71.77]
    },
    "W=2.0": {
        "base": [98.54, 90.27, 98.51, 95.13, 49.18, 82.93, 82.61, 86.86, 85.07, 95.55, 78.55],
        "novel": [95.74, 91.41, 74.99, 97.59, 34.89, 73.74, 78.47, 79.99, 63.73, 65.78, 71.03]
    },
    "W=4.0": {
        "base": [98.45, 90.48, 98.10, 95.60, 48.30, 82.57, 82.90, 87.38, 84.41, 95.93, 78.35],
        "novel": [95.56, 91.45, 74.96, 97.57, 38.33, 74.34, 79.05, 80.39, 65.05, 71.60, 71.77]
    },
    "W=6.0": {
        "base": [98.41, 90.67, 98.17, 95.60, 48.10, 82.38, 83.25, 87.63, 83.84, 96.20, 78.35],
        "novel": [95.70, 91.81, 74.92, 97.89, 37.65, 74.46, 79.36, 80.12, 65.54, 72.76, 71.77]
    },
    "W=8.0": {
        "base": [98.43, 90.85, 98.29, 95.52, 47.68, 82.01, 83.14, 87.19, 84.03, 95.64, 78.35],
        "novel": [95.49, 91.79, 75.51, 97.46, 38.09, 74.89, 79.27, 80.48, 65.70, 75.45, 71.77]
    },
    "W=10.0": {
        "base": [98.34, 90.72, 98.04, 95.41, 48.14, 81.60, 83.14, 87.04, 84.26, 94.86, 78.35],
        "novel": [95.45, 91.82, 75.25, 97.56, 37.81, 75.35, 79.25, 80.80, 65.02, 75.71, 71.77]
    },
    "W=16.0": {
        "base": [98.30, 90.86, 97.79, 95.55, 45.72, 80.78, 82.73, 86.51, 83.87, 93.81, 78.35],
        "novel": [95.70, 91.86, 75.63, 97.50, 37.87, 75.44, 79.33, 81.21, 66.55, 77.67, 71.77]
    }
}

# 2. 计算均值和趋势
w_keys = list(data_raw.keys())
x = np.arange(len(w_keys))
width = 0.25

avg_base = [round(np.mean(data_raw[w]["base"]), 2) for w in w_keys]
avg_novel = [round(np.mean(data_raw[w]["novel"]), 2) for w in w_keys]
avg_hm = [round(2 * b * n / (b + n), 2) for b, n in zip(avg_base, avg_novel)]

# 3. 绘图
fig, ax = plt.subplots(figsize=(15, 9), dpi=120)

# 颜色映射：为11个数据集准备11种颜色
colors = plt.cm.tab20(np.linspace(0, 1, len(datasets)))

# 绘制柱状图（作为背景）
ax.bar(x - width, avg_base, width, label='Avg Base', color='#3498db', alpha=0.15)
ax.bar(x, avg_novel, width, label='Avg Novel', color='#2ecc71', alpha=0.15)
ax.bar(x + width, avg_hm, width, label='HM (Target)', color='#e67e22', alpha=0.3)

# 绘制每个数据集的具体散点
for i, d_name in enumerate(datasets):
    # 提取每个数据集在不同W下的表现
    base_pts = [data_raw[w]["base"][i] if i < len(data_raw[w]["base"]) else None for w in w_keys]
    novel_pts = [data_raw[w]["novel"][i] if i < len(data_raw[w]["novel"]) else None for w in w_keys]

    # 绘制散点，只有第一次循环时添加label以免图例重复
    ax.scatter(x - width, base_pts, color=colors[i], s=40, marker='o', edgecolors='white', linewidths=0.5)
    ax.scatter(x, novel_pts, color=colors[i], s=40, marker='s', edgecolors='white', linewidths=0.5, label=d_name)

# 绘制均值趋势线
ax.plot(x - width, avg_base, color='#2980b9', linewidth=2, linestyle='--', marker='p', label='Base Trend')
ax.plot(x, avg_novel, color='#27ae60', linewidth=2, linestyle='--', marker='p', label='Novel Trend')
ax.plot(x + width, avg_hm, color='#d35400', linewidth=3, marker='D', markersize=8, label='HM Trend')

# 4. 细节调整
ax.set_ylim(min(avg_novel) - 15, 105)
ax.set_xticks(x)
ax.set_xticklabels(w_keys)
ax.set_ylabel('Accuracy (%)', fontweight='bold')
ax.set_title('Per-Dataset Performance Analysis across Weights (W)', fontsize=14, pad=20)

# 图例处理：将数据集图例放在右侧
handles, labels = ax.get_legend_handles_labels()
ax.legend(handles, labels, loc='center left', bbox_to_anchor=(1, 0.5), title="Datasets & Trends", fontsize=9)

# 标注HM具体数值
for i, val in enumerate(avg_hm):
    ax.text(x[i] + width, val + 1.5, f'{val:.2f}', ha='center', va='bottom', fontsize=10, fontweight='bold',
            color='#d35400')

ax.grid(axis='y', linestyle=':', alpha=0.6)
plt.tight_layout()

# 5. 保存
save_path = os.path.join(os.getcwd(), "dataset_specific_analysis.png")
plt.savefig(save_path, bbox_inches='tight')
plt.show()