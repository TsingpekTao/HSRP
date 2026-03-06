import matplotlib.pyplot as plt
import numpy as np
import os

# 1. 原始数据录入
data = {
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
    "W=12.0": {
        "base": [98.47, 90.81, 98.13, 95.75, 47.62, 81.54, 83.15, 86.73, 84.03, 94.94, 78.35],
        "novel": [95.41, 91.87, 75.60, 97.65, 38.23, 75.26, 79.46, 82.02, 66.55, 76.47, 71.77]
    },
    "W=16.0": {
        "base": [98.30, 90.86, 97.79, 95.55, 45.72, 80.78, 82.73, 86.51, 83.87, 93.81, 78.35],
        "novel": [95.70, 91.86, 75.63, 97.50, 37.87, 75.44, 79.33, 81.21, 66.55, 77.67, 71.77]
    }
}

# 2. 计算平均值和 HM (四舍五入保留两位)
w_labels = list(data.keys())
avg_base = []
avg_novel = []
avg_hm = []

for w in w_labels:
    # 计算均值并保留两位小数
    b_mean = round(float(np.mean(data[w]["base"])), 2)
    n_mean = round(float(np.mean(data[w]["novel"])), 2)
    # HM 计算公式: 2 * b * n / (b + n)
    hm_val = round((2 * b_mean * n_mean) / (b_mean + n_mean), 2)

    avg_base.append(b_mean)
    avg_novel.append(n_mean)
    avg_hm.append(hm_val)

# 3. 绘图参数设置
x = np.arange(len(w_labels))
width = 0.25

fig, ax = plt.subplots(figsize=(12, 7), dpi=100)

# 绘制柱状图 (Bar Chart)
b1 = ax.bar(x - width, avg_base, width, label='Base (Mean)', color='#5DADE2', alpha=0.7)
b2 = ax.bar(x, avg_novel, width, label='Novel (Mean)', color='#58D68D', alpha=0.7)
b3 = ax.bar(x + width, avg_hm, width, label='HM (Mean)', color='#F5B041', alpha=0.7)

# 绘制折线连接最高点 (Line Plot)
ax.plot(x - width, avg_base, marker='o', color='#2E86C1', linewidth=1.5, label='Base Trend')
ax.plot(x, avg_novel, marker='s', color='#239B56', linewidth=1.5, label='Novel Trend')
ax.plot(x + width, avg_hm, marker='^', color='#D35400', linewidth=1.5, label='HM Trend')

# 4. 坐标轴优化
all_metrics = avg_base + avg_novel + avg_hm
# 动态设置 Y 轴范围：从最小值减 5 开始，到最大值加 10 结束，增强对比
ax.set_ylim(min(all_metrics) - 5, max(all_metrics) + 10)

ax.set_ylabel('Percentage (%)', fontsize=10)
ax.set_xticks(x)
ax.set_xticklabels(w_labels)
ax.legend(loc='upper right', ncol=2)
ax.grid(axis='y', linestyle='--', alpha=0.3)


# 5. 在柱子上标注数值 (保留两位小数)
def add_labels(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height:.2f}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=8)


add_labels(b1)
add_labels(b2)
add_labels(b3)

plt.tight_layout()

# 6. 保存到本地
save_path = os.path.join(os.getcwd(), "performance_report.png")
plt.savefig(save_path)

print(f"绘图完成！图片已保存至: {save_path}")
plt.show()