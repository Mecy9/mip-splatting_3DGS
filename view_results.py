#!/usr/bin/env python3
"""
查看渲染结果的工具脚本
用于在PPT中展示复现效果
"""

import os
import json
from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

def view_rendered_images(model_path, num_samples=5):
    """查看渲染结果对比图"""
    test_dir = Path(model_path) / "test" / "ours_30000"
    pred_dir = test_dir / "test_preds_-1"
    gt_dir = test_dir / "gt_-1"
    
    if not pred_dir.exists() or not gt_dir.exists():
        print(f"错误: 找不到渲染结果目录")
        return
    
    # 获取所有图像文件
    pred_files = sorted([f for f in pred_dir.glob("*.png")])
    gt_files = sorted([f for f in gt_dir.glob("*.png")])
    
    print(f"\n找到 {len(pred_files)} 张渲染图像")
    print(f"找到 {len(gt_files)} 张真实图像")
    
    # 显示前几张对比图
    num_samples = min(num_samples, len(pred_files))
    fig, axes = plt.subplots(num_samples, 2, figsize=(10, 5*num_samples))
    
    if num_samples == 1:
        axes = axes.reshape(1, -1)
    
    for i in range(num_samples):
        pred_img = Image.open(pred_files[i])
        gt_img = Image.open(gt_files[i])
        
        axes[i, 0].imshow(pred_img)
        axes[i, 0].set_title(f"渲染结果 {pred_files[i].name}", fontsize=12)
        axes[i, 0].axis('off')
        
        axes[i, 1].imshow(gt_img)
        axes[i, 1].set_title(f"真实图像 {gt_files[i].name}", fontsize=12)
        axes[i, 1].axis('off')
    
    plt.tight_layout()
    output_path = "rendering_comparison.png"
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"\n对比图已保存到: {output_path}")
    plt.close()
    
    return pred_files, gt_files

def print_results_summary(model_path):
    """打印结果摘要"""
    results_file = Path(model_path) / "results.json"
    
    if results_file.exists():
        with open(results_file, 'r') as f:
            results = json.load(f)
        
        print("\n" + "="*60)
        print("评估结果摘要")
        print("="*60)
        for method, metrics in results.items():
            print(f"\n方法: {method}")
            print(f"  PSNR:  {metrics['PSNR']:.4f} dB")
            print(f"  SSIM:  {metrics['SSIM']:.4f}")
            print(f"  LPIPS: {metrics['LPIPS']:.4f}")
        print("="*60)
        
        return results
    else:
        print(f"未找到结果文件: {results_file}")
        return None

def get_file_structure(model_path):
    """获取文件结构"""
    model_path = Path(model_path)
    
    print("\n" + "="*60)
    print("文件结构")
    print("="*60)
    
    # 统计文件
    ply_files = list(model_path.rglob("*.ply"))
    png_files = list(model_path.rglob("*.png"))
    json_files = list(model_path.rglob("*.json"))
    
    print(f"\nPLY文件 (3D模型): {len(ply_files)} 个")
    for ply in ply_files[:3]:
        size_mb = ply.stat().st_size / (1024*1024)
        print(f"  - {ply.relative_to(model_path)} ({size_mb:.1f} MB)")
    
    print(f"\nPNG文件 (渲染图像): {len(png_files)} 个")
    test_preds = [p for p in png_files if "test_preds" in str(p)]
    test_gts = [p for p in png_files if "gt_" in str(p)]
    print(f"  - 渲染结果: {len(test_preds)} 张")
    print(f"  - 真实图像: {len(test_gts)} 张")
    
    print(f"\nJSON文件 (配置和结果): {len(json_files)} 个")
    for json_file in json_files:
        print(f"  - {json_file.relative_to(model_path)}")
    
    print("="*60)
    
    return {
        'ply_files': len(ply_files),
        'png_files': len(png_files),
        'json_files': len(json_files)
    }

if __name__ == "__main__":
    import sys
    
    model_path = "benchmark_nerf_synthetic_ours_stmt/chair"
    if len(sys.argv) > 1:
        model_path = sys.argv[1]
    
    print(f"查看模型结果: {model_path}\n")
    
    # 1. 打印文件结构
    get_file_structure(model_path)
    
    # 2. 打印结果摘要
    results = print_results_summary(model_path)
    
    # 3. 生成对比图
    print("\n生成渲染对比图...")
    try:
        view_rendered_images(model_path, num_samples=3)
    except Exception as e:
        print(f"生成对比图时出错: {e}")
        print("提示: 需要安装 matplotlib: pip install matplotlib")

