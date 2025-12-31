#!/usr/bin/env python3
"""
知识图谱快速展示
演示所有知识图谱可视化功能
"""
import json
from pathlib import Path

def show_quick_demo():
    """展示知识图谱功能"""
    
    print("\n" + "="*80)
    print("🎯 知识图谱可视化 - 快速展示")
    print("="*80 + "\n")
    
    print("📚 新增功能说明:\n")
    
    print("1️⃣  交互式命令 (main.py):")
    print("   $ python main.py")
    print("   > query 您的问题")
    print("   > graph              # 查看知识图谱")
    print("   > stats              # 查看系统统计")
    print("   > history            # 查看查询历史")
    print("   > export             # 导出数据")
    print("   > quit\n")
    
    print("2️⃣  演示程序 (demo_knowledge_graph.py):")
    print("   $ python demo_knowledge_graph.py")
    print("   执行5个预定义查询并展示完整的知识图谱\n")
    
    print("3️⃣  详细可视化工具 (show_knowledge_graph.py):")
    print("   $ python show_knowledge_graph.py")
    print("   提供4种不同的可视化视图:")
    print("     • 树形视图 (ASCII Tree)")
    print("     • 统计视图 (Statistics)")
    print("     • 矩阵视图 (Adjacency Matrix)")
    print("     • ASCII艺术 (Visual Art)")
    print("     • 时间线 (Timeline)\n")
    
    print("="*80)
    print("\n📖 详细文档:")
    print("   $ cat KNOWLEDGE_GRAPH_GUIDE.md\n")
    
    print("🚀 推荐使用流程:\n")
    
    print("   步骤1: 进行交互式查询")
    print("   $ python main.py")
    print("   > query 什么是机器学习？")
    print("   > feedback 很好，但希望有代码示例")
    print("   > query 机器学习的代码实现\n")
    
    print("   步骤2: 查看知识图谱")
    print("   > graph")
    print("   > stats")
    print("   > quit\n")
    
    print("   步骤3: 深度分析 (可选)")
    print("   $ python show_knowledge_graph.py\n")
    
    print("="*80)
    print("\n✨ 功能特性:\n")
    
    features = [
        "✅ 自动建立知识网络",
        "✅ 追踪学习进度",
        "✅ 可视化知识关系",
        "✅ 导入导出数据",
        "✅ 多种展示方式",
        "✅ 完整的查询历史",
        "✅ 用户满意度追踪",
        "✅ 自动系统演化"
    ]
    
    for feature in features:
        print(f"   {feature}")
    
    print("\n" + "="*80)
    print("💡 快速开始:")
    print("="*80 + "\n")
    
    print("   1. 运行演示查看效果:")
    print("      python demo_knowledge_graph.py\n")
    
    print("   2. 交互式探索:")
    print("      python main.py\n")
    
    print("   3. 查看详细文档:")
    print("      cat KNOWLEDGE_GRAPH_GUIDE.md\n")
    
    print("="*80 + "\n")

if __name__ == '__main__':
    show_quick_demo()
