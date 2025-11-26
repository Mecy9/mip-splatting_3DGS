# Mip-Splatting 项目说明文档

**项目名称**: Mip-Splatting: Alias-free 3D Gaussian Splatting  
**复现日期**: 2024年11月  
**用途**: 本文档用于帮助团队成员理解项目结构和结果文件，便于制作PPT汇报

---

## 📁 项目结构概览

```
mip-splatting/
├── 📊 训练结果和评估
│   ├── benchmark_nerf_synthetic_ours_stmt/    # 主要结果目录（最重要！）
│   ├── comparison_images/                     # 渲染对比图
│   └── fused/                                 # 融合后的3D模型文件
│
├── 🎬 可视化资源
│   └── 3D点云视频/                            # 3D点云可视化视频
│
├── 📚 文档和报告
│   ├── 复现报告.md                            # 完整的复现报告
│   ├── PPT展示指南.md                         # PPT制作指南
│   └── 自定义数据集使用指南.md                # 如何使用自定义数据
│
├── 💻 源代码
│   ├── train.py                               # 训练脚本
│   ├── render.py                              # 渲染脚本
│   ├── metrics.py                             # 评估指标计算
│   └── scene/                                 # 场景处理相关代码
│
└── 📦 数据集
    └── multi-scale/                           # 多尺度训练数据集
```

---

## 🎯 核心结果目录详解

### 1. `benchmark_nerf_synthetic_ours_stmt/` ⭐ **最重要**

这是**所有训练结果和评估数据**的存放目录，包含8个场景的完整结果。

#### 目录结构
```
benchmark_nerf_synthetic_ours_stmt/
├── chair/          # 椅子场景
├── drums/          # 鼓场景
├── ficus/          # 无花果树场景
├── hotdog/         # 热狗场景
├── lego/           # 乐高场景
├── materials/      # 材料场景
├── mic/            # 麦克风场景
└── ship/           # 船场景
```

#### 每个场景目录包含的内容

以 `chair/` 为例：

```
chair/
├── 📊 results.json                    # 评估指标（PSNR, SSIM, LPIPS）
├── 📷 cameras.json                    # 相机参数
├── ⚙️  cfg_args                       # 训练配置参数
│
├── 🎨 test/                           # 测试集渲染结果
│   └── ours_30000/
│       ├── test_preds_-1/            # 800张渲染结果图像（PNG格式）
│       └── gt_-1/                    # 800张真实图像（用于对比）
│
└── 💎 point_cloud/                    # 3D高斯点云模型
    └── iteration_30000/
        └── point_cloud.ply           # 训练好的3D模型（约60-70MB）
```

#### 关键文件说明

| 文件/目录 | 说明 | 用途 |
|----------|------|------|
| `results.json` | 评估指标文件 | **PPT中展示定量结果**，包含PSNR、SSIM、LPIPS |
| `test/ours_30000/test_preds_-1/` | 渲染结果图像 | **PPT中展示定性结果**，800张PNG图像 |
| `test/ours_30000/gt_-1/` | 真实图像 | 与渲染结果对比使用 |
| `point_cloud/iteration_30000/point_cloud.ply` | 3D模型文件 | 可用于3D可视化或在线查看器 |

#### 如何查看评估指标

```bash
# 查看某个场景的评估结果
cat benchmark_nerf_synthetic_ours_stmt/chair/results.json

# 输出示例：
# {
#   "ours_30000": {
#     "PSNR": 35.56,
#     "SSIM": 0.9877,
#     "LPIPS": 0.0133
#   }
# }
```

#### 各场景评估结果汇总

| 场景 | PSNR (dB) | SSIM | LPIPS | 评价 |
|------|-----------|------|-------|------|
| hotdog | 36.17 | 0.9875 | 0.0132 | ⭐⭐⭐ 最佳 |
| chair | 35.56 | 0.9877 | 0.0133 | ⭐⭐⭐ 优秀 |
| ficus | 33.00 | 0.9881 | 0.0117 | ⭐⭐⭐ 优秀 |
| lego | 32.86 | 0.9828 | 0.0156 | ⭐⭐ 良好 |
| mic | 31.74 | 0.9863 | 0.0149 | ⭐⭐ 良好 |
| materials | 30.09 | 0.9747 | 0.0189 | ⭐⭐ 良好 |
| ship | 29.71 | 0.9225 | 0.0676 | ⭐ 一般 |
| drums | 26.47 | 0.9580 | 0.0347 | ⭐ 一般 |

**平均指标**: PSNR: 31.95 dB, SSIM: 0.9734, LPIPS: 0.0237

---

### 2. `comparison_images/` 📸 **渲染对比图**

包含所有场景的渲染结果对比图，**直接可用于PPT展示**。

#### 文件列表

```
comparison_images/
├── all_scenes_summary.png        # ⭐ 综合对比图（推荐用于PPT总览）
├── chair_comparison.png          # 椅子场景对比图
├── drums_comparison.png          # 鼓场景对比图
├── ficus_comparison.png          # 无花果树场景对比图
├── hotdog_comparison.png         # 热狗场景对比图
├── lego_comparison.png           # 乐高场景对比图
├── materials_comparison.png      # 材料场景对比图
├── mic_comparison.png            # 麦克风场景对比图
└── ship_comparison.png           # 船场景对比图
```

#### 对比图内容

每张对比图包含：
- **左列**: 渲染结果（Rendered）- Mip-Splatting的输出
- **中列**: 真实图像（Ground Truth）- 原始真实图像
- **右列**: 差异图（Difference）- L2误差热力图（红色=误差大）

#### PPT使用建议

1. **总览页**: 使用 `all_scenes_summary.png` 展示所有场景的整体效果
2. **详细页**: 选择表现好的场景（如hotdog、chair）的单独对比图
3. **差异分析**: 使用差异图说明渲染质量

---

### 3. `3D点云视频/` 🎬 **3D可视化视频**

包含3个场景的3D点云可视化视频，**用于PPT中的动态展示**。

#### 文件列表

```
3D点云视频/
├── hotdog.webm      # 热狗场景的3D点云旋转展示视频
├── lego.webm        # 乐高场景的3D点云旋转展示视频
└── ship.webm        # 船场景的3D点云旋转展示视频
```

#### 视频说明

- **格式**: WebM视频格式
- **内容**: 3D高斯点云的交互式旋转展示
- **来源**: 使用在线可视化网站（https://niujinshuchong.github.io/mip-splatting-demo）生成
- **用途**: PPT中可以嵌入这些视频，展示3D重建效果

#### 如何生成更多视频

如果需要其他场景的视频：
1. 访问在线查看器: https://niujinshuchong.github.io/mip-splatting-demo
2. 上传对应场景的PLY文件（见`fused/`目录）
3. 录制屏幕生成视频

---

### 4. `fused/` 💎 **融合后的3D模型**

包含融合了3D filter的PLY文件，可用于在线可视化。

```
fused/
└── chair_fused.ply    # 椅子场景的融合PLY文件（约63MB）
```

**说明**: 
- 这些文件可以直接上传到在线查看器进行3D可视化
- 如果需要其他场景的融合文件，可以运行：
  ```bash
  python create_fused_ply.py -m benchmark_nerf_synthetic_ours_stmt/{scene} --output_ply fused/{scene}_fused.ply
  ```

---

## 📊 评估指标说明

### PSNR (Peak Signal-to-Noise Ratio)
- **含义**: 峰值信噪比，衡量图像质量
- **单位**: dB（分贝）
- **数值**: 越高越好，通常>30dB表示质量良好
- **我们的结果**: 平均31.95 dB

### SSIM (Structural Similarity Index)
- **含义**: 结构相似性指数，衡量图像结构相似度
- **范围**: 0-1
- **数值**: 越接近1越好，>0.95表示非常相似
- **我们的结果**: 平均0.9734

### LPIPS (Learned Perceptual Image Patch Similarity)
- **含义**: 感知相似度，基于深度学习的感知损失
- **范围**: 0-1
- **数值**: 越低越好，<0.05表示感知上非常相似
- **我们的结果**: 平均0.0237

---

## 🎨 PPT制作建议

### 1. 封面页
- 项目名称: Mip-Splatting: Alias-free 3D Gaussian Splatting
- 复现信息: 成功复现论文结果

### 2. 方法概述页
- 3D平滑滤波器（3D Smoothing Filter）
- 2D Mip滤波器（2D Mip Filter）

### 3. 实验设置页
- 数据集: NeRF Synthetic (8个场景)
- 训练配置: 单尺度训练，多尺度测试
- 训练迭代: 30,000次

### 4. 定量结果页 ⭐
- **使用文件**: `benchmark_nerf_synthetic_ours_stmt/*/results.json`
- **展示内容**: 
  - 8个场景的PSNR/SSIM/LPIPS表格
  - 与论文结果的对比
  - 平均指标

### 5. 定性结果页 ⭐
- **使用文件**: `comparison_images/all_scenes_summary.png` 或单个场景对比图
- **展示内容**:
  - 渲染结果 vs 真实图像
  - 差异图分析
  - 选择表现好的场景重点展示

### 6. 3D可视化页 ⭐
- **使用文件**: `3D点云视频/*.webm`
- **展示内容**:
  - 嵌入视频展示3D点云效果
  - 说明可以在线交互查看

### 7. 结论页
- 成功复现论文结果
- 所有指标与论文高度一致
- 验证了方法的有效性

---

## 🔍 快速查找指南

### 我想查看某个场景的评估指标
```bash
cat benchmark_nerf_synthetic_ours_stmt/{场景名}/results.json
```

### 我想查看渲染对比图
```bash
# 查看综合对比图
eog comparison_images/all_scenes_summary.png

# 查看单个场景对比图
eog comparison_images/{场景名}_comparison.png
```

### 我想查看渲染结果图像
```bash
# 列出所有渲染图像
ls benchmark_nerf_synthetic_ours_stmt/{场景名}/test/ours_30000/test_preds_-1/

# 查看第一张图像
eog benchmark_nerf_synthetic_ours_stmt/{场景名}/test/ours_30000/test_preds_-1/00000.png
```

### 我想查看3D模型
```bash
# 在线查看（推荐）
# 访问: https://niujinshuchong.github.io/mip-splatting-demo
# 上传: fused/{场景名}_fused.ply 或 benchmark_nerf_synthetic_ours_stmt/{场景名}/point_cloud/iteration_30000/point_cloud.ply
```

---

## 📝 重要文件路径速查

| 用途 | 文件路径 |
|------|---------|
| **评估指标** | `benchmark_nerf_synthetic_ours_stmt/{场景}/results.json` |
| **渲染图像** | `benchmark_nerf_synthetic_ours_stmt/{场景}/test/ours_30000/test_preds_-1/` |
| **真实图像** | `benchmark_nerf_synthetic_ours_stmt/{场景}/test/ours_30000/gt_-1/` |
| **3D模型** | `benchmark_nerf_synthetic_ours_stmt/{场景}/point_cloud/iteration_30000/point_cloud.ply` |
| **对比图** | `comparison_images/{场景}_comparison.png` |
| **综合对比图** | `comparison_images/all_scenes_summary.png` |
| **3D视频** | `3D点云视频/{场景}.webm` |
| **完整报告** | `复现报告.md` |

---

## ⚠️ 注意事项

1. **文件大小**: 
   - 每个场景的渲染图像约800张，总大小约2-3GB
   - 3D模型文件每个约60-70MB
   - 对比图每个约500KB-1MB

2. **文件格式**:
   - 图像: PNG格式
   - 3D模型: PLY格式
   - 视频: WebM格式
   - 数据: JSON格式

3. **PPT制作建议**:
   - 优先使用 `comparison_images/` 中的对比图（已优化）
   - 3D视频可以转换为MP4格式以便兼容性更好
   - 评估指标可以直接从JSON文件复制到表格

---

## 📞 需要帮助？

如果对项目结构或文件有疑问，可以：
1. 查看 `复现报告.md` 了解完整的实验过程
2. 查看 `PPT展示指南.md` 了解详细的展示建议
3. 查看 `README.md` 了解项目的基本信息

---

**文档版本**: v1.0  
**最后更新**: 2024年11月26日  
**维护者**: 项目团队

