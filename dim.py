#!/usr/bin/env python
# -*- coding: UTF-8 -*-
'''
@Project ：HiCroPL 
@File    ：dim.py
@IDE     ：PyCharm 
@Author  ：TsingPekTao
@Date    ：2026/2/26 16:43 
'''
import matplotlib.pyplot as plt
import numpy as np
import os

# 1. 准备数据
datasets = ["Caltech101", "Food101", "Flowers", "Pets", "Aircraft", "Cars", "Sun397", "UCF101", "DTD", "EuroSAT", "ImageNet"]
dims = ["dim=512", "dim=768"]

data_raw = {
    "dim=512": {
        "base": [98.54, 90.88, 98.29, 95.60, 48.30, 81.60, 83.25, 86.73, 84.03, 93.81, 78.35],
        "novel": [95.74, 91.89, 75.51, 97.89, 38.33, 75.35, 79.36, 82.02, 66.55, 77.67, 71.77]
    },
    "dim=768": {
        "base": [98.49, 90.76, 98.17, 95.41, 47.10, 82.03, 83.06, 87.04, 83.45, 94.12, 78.15],
        "novel": [95.05, 91.81, 75.58, 97.46, 34.93, 74.36, 78.96, 81.67, 66.47, 74.93, 71.03]
    }
}

# 2. 计算 HM
def calc_hm_list(base, novel):
    return [round(2*b*n/(b+n), 2) for b, n in zip(base, novel)]

hm_512 = calc_hm_list(data_raw["dim=512"]["base"], data_raw["dim=512"]["novel"])
hm_768 = calc_hm_list(data_raw["dim=768"]["base"], data_raw["dim=768"]["novel"])

avg_hm_512 = round(np.mean(hm_512), 2)
avg_hm_768 = round(np.mean(hm_768), 2)

# 3. 绘图布局 (左右镜像图 + 下方对比图)
fig = plt.figure(figsize=(16, 10), dpi=100)
# 上方两个子图，下方一个子图
ax_left = plt.subplot2grid((3, 2), (0, 0), rowspan=2)
ax_right = plt.subplot2grid((3, 2), (0, 1), rowspan=2, sharey=ax_left)
ax_bottom = plt.subplot2grid((3, 2), (2, 0), colspan=2)

y_pos = np.arange(len(datasets))
width = 0.4

# --- A. 左侧：Dim=512 表现 ---
ax_left.barh(y_pos - width/2, data_raw["dim=512"]["base"], width, label='Base', color='#3498DB', alpha=0.8)
ax_left.barh(y_pos + width/2, data_raw["dim=512"]["novel"], width, label='Novel', color='#2ECC71', alpha=0.8)
ax_left.set_yticks(y_pos)
ax_left.set_yticklabels(datasets)
ax_left.invert_xaxis() # 镜像效果：坐标轴反转
ax_left.set_title("Dimension = 512 Performance", fontweight='bold')
ax_left.set_xlim(105, 0) # 限制范围并反向
ax_left.grid(axis='x', linestyle=':', alpha=0.6)

# --- B. 右侧：Dim=768 表现 ---
ax_right.barh(y_pos - width/2, data_raw["dim=768"]["base"], width, color='#3498DB', alpha=0.8)
ax_right.barh(y_pos + width/2, data_raw["dim=768"]["novel"], width, color='#2ECC71', alpha=0.8)
ax_right.set_yticks(y_pos)
ax_right.set_yticklabels([]) # 隐藏右侧纵标，共用中间空间
ax_right.set_title("Dimension = 768 Performance", fontweight='bold')
ax_right.set_xlim(0, 105)
ax_right.grid(axis='x', linestyle=':', alpha=0.6)

# 添加图例
ax_left.legend(loc='lower left')

# --- C. 下方：HM 均值直接对比 ---
labels = ['Dim=512', 'Dim=768']
values = [avg_hm_512, avg_hm_768]
colors = ['#5DADE2', '#F5B041']
bars = ax_bottom.barh(labels, values, color=colors, height=0.6, alpha=0.8)

for bar in bars:
    w = bar.get_width()
    ax_bottom.text(w + 1, bar.get_y() + bar.get_height()/2, f'{w:.2f}', va='center', fontweight='bold')

ax_bottom.set_xlim(0, 100)
ax_bottom.set_title("Global Mean HM Score Comparison", fontweight='bold')
ax_bottom.set_xlabel("Average Score (%)")

plt.suptitle("Impact of Representation Dimension on Open-Vocabulary Performance", fontsize=16, fontweight='bold', y=0.98)
plt.tight_layout()

# 4. 保存
save_path = os.path.join(os.getcwd(), "dim_comparison_mirror.png")
plt.savefig(save_path, bbox_inches='tight')
plt.show()