#!/usr/bin/env python3
"""
知识图谱演示
展示学习后的用户知识图谱
"""
import sys
from coordinator import Coordinator

def demo_knowledge_graph():
    """演示知识图谱功能"""
    
    print("\n" + "="*80)
    print("🎯 知识搜索系统 - 知识图谱演示")
    print("="*80 + "\n")
    
    coordinator = Coordinator("demo_user")
    
    # 执行多个查询来构建图谱
    queries = [
        "什么是人工智能？",
        "深度学习和机器学习的区别",
        "神经网络的工作原理",
        "什么是自然语言处理？",
        "计算机视觉有什么应用？"
    ]
    
    print("📝 执行多个查询来构建知识图谱...\n")
    
    for i, query in enumerate(queries, 1):
        print(f"\n[{i}/{len(queries)}] 查询: {query}")
        print("-" * 60)
        
        try:
            result = coordinator.process_query(query)
            
            # 显示简洁结果
            summary = result.get('summary', '')[:100]
            eval_score = result.get('evaluation', {}).get('overall_score', 0)
            
            print(f"答案: {summary}...")
            print(f"评分: {eval_score:.2f}/1.0")
            print(f"状态: ✅ 完成")
            
        except Exception as e:
            print(f"❌ 查询失败: {e}")
    
    # 显示构建的知识图谱
    print("\n\n" + "="*80)
    print("📚 构建的知识图谱")
    print("="*80 + "\n")
    
    graph_data = coordinator.interest_graph.export()
    nodes = graph_data.get('nodes', {})
    edges = graph_data.get('edges', {})
    
    print(f"📊 统计信息:")
    print(f"   节点数: {len(nodes)}")
    print(f"   关系数: {len(edges)}")
    print(f"   查询数: {len(queries)}\n")
    
    # 显示节点信息
    print("📌 知识节点 (按重要性):")
    sorted_nodes = sorted(
        nodes.items(),
        key=lambda x: x[1].get('importance_score', 0),
        reverse=True
    )
    
    for i, (name, data) in enumerate(sorted_nodes[:10], 1):
        freq = data.get('frequency', 0)
        score = data.get('importance_score', 0)
        bar = "▓" * int(score * 20)
        print(f"   {i:2d}. {name:<20} [{bar:<20}] 分:{score:.2f} 频:{freq}")
    
    # 显示关系信息
    print("\n\n🔗 知识关系 (按权重):")
    sorted_edges = sorted(
        edges.items(),
        key=lambda x: x[1].get('weight', 0),
        reverse=True
    )
    
    for i, (edge_key, edge_data) in enumerate(sorted_edges[:10], 1):
        if '->' in edge_key:
            source, target = edge_key.split('->')
            weight = edge_data.get('weight', 0)
            interactions = edge_data.get('interaction_count', 0)
            
            arrow = "═" * min(int(weight * 10), 15) + ">"
            print(f"   {i:2d}. {source:<15} {arrow:<20} {target:<15}")
            print(f"       权重:{weight:.2f} | 次数:{interactions}")
    
    # 显示查询历史
    print("\n\n📋 查询历史:")
    query_history = graph_data.get('query_history', [])
    
    for i, q in enumerate(query_history, 1):
        query = q.get('query', '')
        satisfaction = q.get('satisfaction', 0)
        timestamp = q.get('timestamp', '')[:10]
        
        stars = "⭐" * int(satisfaction * 5)
        print(f"   {i}. [{timestamp}] {query}")
        print(f"      满意度: {satisfaction:.2f} {stars}")
    
    # 显示图谱拓扑
    print("\n\n🗺️  图谱拓扑结构:")
    print("\n   (按关系连接的核心节点)\n")
    
    # 找核心节点
    top_nodes = [n[0] for n in sorted_nodes[:5]]
    
    print("   核心节点:")
    for i, node in enumerate(top_nodes, 1):
        print(f"   {i}. 🔹 {node}")
    
    print("\n   节点关系:")
    for edge_key, edge_data in sorted_edges[:8]:
        if '->' in edge_key:
            source, target = edge_key.split('->')
            if source in top_nodes or target in top_nodes:
                weight = edge_data.get('weight', 0)
                print(f"      {source} → {target} ({weight:.2f})")
    
    print("\n\n" + "="*80)
    print("✨ 知识图谱演示完成！")
    print("="*80)
    
    print("\n💡 提示:")
    print("   1. 使用 'python main.py' 进行交互式查询")
    print("   2. 使用 'graph' 命令查看知识图谱")
    print("   3. 使用 'show_knowledge_graph.py' 查看详细可视化")
    print()

if __name__ == '__main__':
    demo_knowledge_graph()
