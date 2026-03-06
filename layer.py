import matplotlib.pyplot as plt
import numpy as np
import os

# 1. 数据准备
datasets = ["Caltech101", "Food101", "Flowers", "Pets", "Aircraft", "Cars", "Sun397", "UCF101", "DTD", "EuroSAT", "ImageNet"]
layers_label = ["Layer 5", "Layer 6", "Layer 7", "Layer 8", "Layer 9"]
layer_keys = ["layer=5", "layer=6", "layer=7", "layer=8", "layer=9"]

data_raw = {
    "layer=5": {
        "base": [98.30, 90.73, 98.07, 95.53, 46.42, 81.52, 82.97, 86.99, 84.14, 93.95, 78.15],
        "novel": [95.31, 91.81, 74.25, 97.41, 38.21, 74.99, 79.54, 80.73, 64.45, 72.52, 70.57]
    },
    "layer=6": {
        "base": [98.37, 90.81, 97.78, 95.16, 47.62, 81.56, 83.15, 87.52, 83.64, 94.94, 78.55],
        "novel": [95.34, 91.87, 74.49, 97.34, 38.23, 75.18, 79.46, 79.46, 66.19, 76.47, 71.03]
    },
    "layer=7": {
        "base": [98.43, 90.74, 98.10, 95.45, 46.28, 81.42, 83.25, 87.45, 83.91, 93.92, 78.35],
        "novel": [95.20, 91.85, 75.39, 97.43, 37.27, 75.28, 79.33, 80.33, 66.02, 74.48, 71.27]
    },
    "layer=8": {
        "base": [98.34, 90.62, 97.53, 95.75, 45.96, 81.55, 83.13, 87.23, 84.03, 93.23, 78.23],
        "novel": [95.20, 91.79, 75.77, 97.65, 38.13, 75.18, 79.32, 80.42, 66.55, 75.59, 71.77]
    },
    "layer=9": {
        "base": [98.47, 90.66, 97.56, 95.55, 44.60, 81.54, 82.81, 86.73, 83.26, 92.93, 77.90],
        "novel": [95.41, 91.76, 75.39, 97.52, 38.25, 75.26, 79.72, 82.02, 66.30, 73.92, 71.27]
    }
}

# 2. 统计计算 (取各层平均值用于底部 HM 展现)
avg_hm = []
for key in layer_keys:
    b_mean = np.mean(data_raw[key]["base"])
    n_mean = np.mean(data_raw[key]["novel"])
    avg_hm.append(round(2 * b_mean * n_mean / (b_mean + n_mean), 2))

# 3. 绘图布局
fig = plt.figure(figsize=(16, 12), dpi=100)
gs = fig.add_gridspec(2, 2, height_ratios=[1.2, 0.8], hspace=0.3, wspace=0.3)

ax_base = fig.add_subplot(gs[0, 0])  # 左上：Base 横向柱状图
ax_novel = fig.add_subplot(gs[0, 1]) # 右上：Novel 横向柱状图
ax_hm = fig.add_subplot(gs[1, :])    # 下方：HM 纵向趋势图

y_pos = np.arange(len(datasets))
height = 0.15 # 每一层的柱子宽度

# --- A. 绘制左上 Base 横向柱状图 ---
colors_list = ['#AED6F1', '#85C1E9', '#5DADE2', '#3498DB', '#2E86C1']
for i, key in enumerate(layer_keys):
    ax_base.barh(y_pos + i*height, data_raw[key]["base"], height, label=layers_label[i], color=colors_list[i])

ax_base.set_yticks(y_pos + height*2)
ax_base.set_yticklabels(datasets)
ax_base.invert_yaxis()  # 让第一个数据集在最上面
ax_base.set_xlabel("Accuracy (%)")
ax_base.set_title("Base Performance per Dataset", fontweight='bold')
ax_base.set_xlim(30, 105)
ax_base.grid(axis='x', linestyle='--', alpha=0.5)

# --- B. 绘制右上 Novel 横向柱状图 ---
colors_novel = ['#A9DFBF', '#7DCEA0', '#52BE80', '#2ECC71', '#28B463']
for i, key in enumerate(layer_keys):
    ax_novel.barh(y_pos + i*height, data_raw[key]["novel"], height, label=layers_label[i], color=colors_novel[i])

ax_novel.set_yticks(y_pos + height*2)
ax_novel.set_yticklabels(datasets)
ax_novel.invert_yaxis()
ax_novel.set_xlabel("Accuracy (%)")
ax_novel.set_title("Novel Performance per Dataset", fontweight='bold')
ax_novel.set_xlim(30, 105)
ax_novel.grid(axis='x', linestyle='--', alpha=0.5)
ax_novel.legend(loc='lower right', fontsize=8)

# --- C. 绘制下方 HM 纵向柱状图 ---
x_hm = np.arange(len(layers_label))
bars = ax_hm.bar(x_hm, avg_hm, color='#F5B041', alpha=0.7, width=0.5, label='Avg HM Score')
ax_hm.plot(x_hm, avg_hm, marker='D', color='#D35400', linewidth=2, label='Trend')

# 标注数值
for bar in bars:
    h = bar.get_height()
    ax_hm.text(bar.get_x() + bar.get_width()/2, h + 0.5, f'{h:.2f}', ha='center', fontweight='bold')

ax_hm.set_xticks(x_hm)
ax_hm.set_xticklabels(layers_label)
ax_hm.set_ylim(min(avg_hm)-2, max(avg_hm)+3)
ax_hm.set_ylabel("HM Score")
# ax_hm.set_title("Overall Combined Efficiency (Harmonic Mean)", fontweight='bold')
ax_hm.legend()

# plt.suptitle("Multi-Layer Sensitivity Analysis: Base, Novel and Combined HM", fontsize=18, fontweight='bold', y=0.96)

# 4. 保存
save_path = os.path.join(os.getcwd(), "dashboard_style_plot.png")
plt.savefig(save_path, bbox_inches='tight')
print(f"仪表盘风格图表已保存至: {save_path}")
plt.show()