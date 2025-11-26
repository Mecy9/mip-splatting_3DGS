#!/usr/bin/env python3
"""
为所有场景生成渲染结果对比图
用于展示每个场景的实现效果
"""

import os
import json
from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False

def load_results(scene_path):
    """加载场景的评估结果"""
    results_file = Path(scene_path) / "results.json"
    if results_file.exists():
        with open(results_file, 'r') as f:
            results = json.load(f)
        return results.get("ours_30000", {})
    return {}

def generate_scene_comparison(scene_name, base_path="benchmark_nerf_synthetic_ours_stmt", num_samples=4):
    """为单个场景生成对比图"""
    scene_path = Path(base_path) / scene_name
    test_dir = scene_path / "test" / "ours_30000"
    pred_dir = test_dir / "test_preds_-1"
    gt_dir = test_dir / "gt_-1"
    
    if not pred_dir.exists() or not gt_dir.exists():
        print(f"警告: {scene_name} 场景缺少渲染结果")
        return None
    
    # 加载评估结果
    results = load_results(scene_path)
    
    # 获取所有图像文件
    pred_files = sorted([f for f in pred_dir.glob("*.png")])
    gt_files = sorted([f for f in gt_dir.glob("*.png")])
    
    if len(pred_files) == 0:
        print(f"警告: {scene_name} 场景没有渲染图像")
        return None
    
    # 均匀采样图像
    indices = np.linspace(0, len(pred_files) - 1, num_samples, dtype=int)
    
    # 创建对比图
    fig = plt.figure(figsize=(16, 4 * num_samples))
    gs = gridspec.GridSpec(num_samples, 3, figure=fig, width_ratios=[1, 1, 1], hspace=0.3, wspace=0.1)
    
    # 添加标题
    title_text = f"Scene: {scene_name.upper()}"
    if results:
        title_text += f" | PSNR: {results.get('PSNR', 0):.2f} dB | SSIM: {results.get('SSIM', 0):.4f} | LPIPS: {results.get('LPIPS', 0):.4f}"
    fig.suptitle(title_text, fontsize=16, fontweight='bold', y=0.995)
    
    for i, idx in enumerate(indices):
        pred_img = Image.open(pred_files[idx])
        gt_img = Image.open(gt_files[idx])
        
        # 计算差异图
        pred_array = np.array(pred_img.convert('RGB')).astype(np.float32)
        gt_array = np.array(gt_img.convert('RGB')).astype(np.float32)
        diff = np.abs(pred_array - gt_array)
        diff_normalized = (diff / diff.max() * 255).astype(np.uint8) if diff.max() > 0 else diff.astype(np.uint8)
        diff_img = Image.fromarray(diff_normalized)
        
        # 渲染结果
        ax1 = fig.add_subplot(gs[i, 0])
        ax1.imshow(pred_img)
        ax1.set_title(f"Rendered\n{pred_files[idx].name}", fontsize=10, fontweight='bold')
        ax1.axis('off')
        
        # 真实图像
        ax2 = fig.add_subplot(gs[i, 1])
        ax2.imshow(gt_img)
        ax2.set_title(f"Ground Truth\n{gt_files[idx].name}", fontsize=10, fontweight='bold')
        ax2.axis('off')
        
        # 差异图
        ax3 = fig.add_subplot(gs[i, 2])
        ax3.imshow(diff_img, cmap='hot')
        ax3.set_title(f"Difference\n(L2 Error)", fontsize=10, fontweight='bold')
        ax3.axis('off')
    
    # 保存图像
    output_dir = Path("comparison_images")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"{scene_name}_comparison.png"
    plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    
    print(f"✓ {scene_name}: 已生成对比图 -> {output_path}")
    return output_path

def generate_all_scenes_summary(base_path="benchmark_nerf_synthetic_ours_stmt", num_samples_per_scene=3):
    """生成所有场景的综合对比图"""
    scenes = ["chair", "drums", "ficus", "hotdog", "lego", "materials", "mic", "ship"]
    
    # 收集所有场景的结果
    all_results = {}
    for scene in scenes:
        scene_path = Path(base_path) / scene
        results = load_results(scene_path)
        if results:
            all_results[scene] = results
    
    # 创建综合对比图
    fig = plt.figure(figsize=(20, 12))
    gs = gridspec.GridSpec(8, 4, figure=fig, hspace=0.4, wspace=0.1)
    
    fig.suptitle("Mip-Splatting: All Scenes Comparison (Rendered vs Ground Truth)", 
                 fontsize=18, fontweight='bold', y=0.995)
    
    for scene_idx, scene in enumerate(scenes):
        scene_path = Path(base_path) / scene
        test_dir = scene_path / "test" / "ours_30000"
        pred_dir = test_dir / "test_preds_-1"
        gt_dir = test_dir / "gt_-1"
        
        if not pred_dir.exists() or not gt_dir.exists():
            continue
        
        pred_files = sorted([f for f in pred_dir.glob("*.png")])
        gt_files = sorted([f for f in gt_dir.glob("*.png")])
        if len(pred_files) == 0:
            continue
        
        # 选择中间的一张图像作为代表
        sample_idx = len(pred_files) // 2
        pred_img = Image.open(pred_files[sample_idx])
        gt_img = Image.open(gt_files[sample_idx])
        
        # 获取评估指标
        results = all_results.get(scene, {})
        metrics_text = f"PSNR: {results.get('PSNR', 0):.2f} dB\n"
        metrics_text += f"SSIM: {results.get('SSIM', 0):.4f}\n"
        metrics_text += f"LPIPS: {results.get('LPIPS', 0):.4f}"
        
        # 渲染结果
        ax1 = fig.add_subplot(gs[scene_idx, 0])
        ax1.imshow(pred_img)
        ax1.set_title(f"{scene.upper()}\nRendered", fontsize=11, fontweight='bold')
        ax1.axis('off')
        
        # 真实图像
        ax2 = fig.add_subplot(gs[scene_idx, 1])
        ax2.imshow(gt_img)
        ax2.set_title("Ground Truth", fontsize=11, fontweight='bold')
        ax2.axis('off')
        
        # 差异图
        pred_array = np.array(pred_img.convert('RGB')).astype(np.float32)
        gt_array = np.array(gt_img.convert('RGB')).astype(np.float32)
        diff = np.abs(pred_array - gt_array)
        diff_normalized = (diff / diff.max() * 255).astype(np.uint8) if diff.max() > 0 else diff.astype(np.uint8)
        diff_img = Image.fromarray(diff_normalized)
        
        ax3 = fig.add_subplot(gs[scene_idx, 2])
        ax3.imshow(diff_img, cmap='hot')
        ax3.set_title("Difference", fontsize=11, fontweight='bold')
        ax3.axis('off')
        
        # 指标文本
        ax4 = fig.add_subplot(gs[scene_idx, 3])
        ax4.axis('off')
        ax4.text(0.1, 0.5, metrics_text, fontsize=10, verticalalignment='center',
                family='monospace', fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # 保存综合对比图
    output_dir = Path("comparison_images")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / "all_scenes_summary.png"
    plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    
    print(f"\n✓ 综合对比图已生成 -> {output_path}")
    return output_path

def main():
    """主函数"""
    scenes = ["chair", "drums", "ficus", "hotdog", "lego", "materials", "mic", "ship"]
    base_path = "benchmark_nerf_synthetic_ours_stmt"
    
    print("="*70)
    print("生成所有场景的渲染对比图")
    print("="*70)
    print()
    
    # 为每个场景生成单独的对比图
    print("正在为每个场景生成对比图...")
    for scene in scenes:
        try:
            generate_scene_comparison(scene, base_path, num_samples=4)
        except Exception as e:
            print(f"✗ {scene}: 生成失败 - {e}")
    
    print()
    print("="*70)
    
    # 生成综合对比图
    print("\n正在生成综合对比图...")
    try:
        generate_all_scenes_summary(base_path, num_samples_per_scene=1)
    except Exception as e:
        print(f"✗ 综合对比图生成失败 - {e}")
    
    print()
    print("="*70)
    print("完成！所有对比图已保存到 comparison_images/ 目录")
    print("="*70)
    
    # 打印结果统计
    print("\n场景评估指标汇总:")
    print("-"*70)
    print(f"{'场景':<12} {'PSNR (dB)':<12} {'SSIM':<12} {'LPIPS':<12}")
    print("-"*70)
    
    for scene in scenes:
        scene_path = Path(base_path) / scene
        results = load_results(scene_path)
        if results:
            print(f"{scene:<12} {results.get('PSNR', 0):>10.2f}  {results.get('SSIM', 0):>10.4f}  {results.get('LPIPS', 0):>10.4f}")
    
    print("-"*70)

if __name__ == "__main__":
    main()

