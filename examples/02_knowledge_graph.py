#!/usr/bin/env python3
"""
示例2: 知识图谱使用
展示如何构建和利用知识图谱
"""

from coordinator import Coordinator
import json


def example_build_knowledge_graph():
    """示例：构建知识图谱"""
    
    print("\n" + "="*80)
    print("示例1: 构建和查看知识图谱")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="student1")
    
    # 执行相关查询来构建图谱
    queries = [
        "什么是数据科学？",
        "数据科学中的机器学习",
        "深度学习和神经网络",
        "数据可视化的重要性"
    ]
    
    print("📚 构建知识图谱中...\n")
    
    for i, query in enumerate(queries, 1):
        print(f"   [{i}/{len(queries)}] {query}")
        coordinator.process_query(query)
    
    # 获取图谱信息
    graph_data = coordinator.interest_graph.export()
    nodes = graph_data.get('nodes', {})
    edges = graph_data.get('edges', {})
    
    print(f"\n✅ 知识图谱构建完成：")
    print(f"   知识节点: {len(nodes)} 个")
    print(f"   知识关系: {len(edges)} 条\n")
    
    # 显示热门话题
    print("🏆 热门知识点:")
    sorted_nodes = sorted(
        nodes.items(),
        key=lambda x: x[1]['frequency'],
        reverse=True
    )
    
    for i, (name, node) in enumerate(sorted_nodes[:5], 1):
        print(f"   {i}. {name}: 频率={node['frequency']}, 重要性={node['importance_score']:.2f}")


def example_query_context():
    """示例：获取查询的上下文"""
    
    print("\n" + "="*80)
    print("示例2: 查询的上下文和建议")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="student2")
    
    # 建立初始知识
    for query in ["数据科学基础", "Python编程", "数据分析"]:
        coordinator.process_query(query)
    
    # 获取新查询的上下文
    test_query = "如何用Python进行数据分析？"
    print(f"📝 新查询: {test_query}\n")
    
    context = coordinator.interest_graph.get_context_for_query(test_query)
    
    print("📊 查询上下文信息:")
    print(f"   关键词: {', '.join(context['keywords'])}")
    
    if context['related_terms']:
        print(f"   相关术语: {', '.join(context['related_terms'][:3])}")
    
    if context['similar_past_queries']:
        print(f"   相似历史查询:")
        for q in context['similar_past_queries']:
            print(f"      - {q['query']} (相似度: {q['similarity']:.2f})")
    
    if context['suggested_refinements']:
        print(f"   建议优化:")
        for suggestion in context['suggested_refinements'][:3]:
            print(f"      - {suggestion}")


def example_evolve_system():
    """示例：系统演化"""
    
    print("\n" + "="*80)
    print("示例3: 系统演化和自我改进")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="student3")
    
    # 执行多个查询
    print("执行初始查询...\n")
    queries = ["Python基础", "Python高级特性", "Python框架"]
    
    for query in queries:
        coordinator.process_query(query)
    
    # 显示演化前的状态
    stats_before = coordinator.interest_graph.get_statistics()
    print(f"演化前状态:")
    print(f"   节点数: {stats_before['total_nodes']}")
    print(f"   边数: {stats_before['total_edges']}\n")
    
    # 触发系统演化
    print("触发系统演化...\n")
    evolution_report = coordinator.evolve()
    
    # 显示演化结果
    print("演化报告:")
    if 'pruned_nodes' in evolution_report:
        print(f"   ✂️ 剪枝节点: {evolution_report.get('pruned_nodes', 0)}")
    
    stats_after = coordinator.interest_graph.get_statistics()
    print(f"   📊 演化后节点数: {stats_after['total_nodes']}")
    print(f"   📊 演化后边数: {stats_after['total_edges']}\n")


def example_export_import():
    """示例：导出和导入系统状态"""
    
    print("\n" + "="*80)
    print("示例4: 导出和导入系统状态")
    print("="*80 + "\n")
    
    # 创建并训练第一个系统
    print("创建系统1并执行查询...\n")
    coordinator1 = Coordinator(user_id="user_a")
    
    for query in ["机器学习", "神经网络", "深度学习"]:
        coordinator1.process_query(query)
    
    # 导出状态
    state = coordinator1.export_state()
    print(f"✅ 导出系统状态:")
    print(f"   用户ID: {state['user_id']}")
    print(f"   查询数: {len(state.get('agent_a_history', []))}")
    print(f"   图谱节点: {state['graph_statistics']['total_nodes']}\n")
    
    # 创建新系统并导入状态
    print("创建系统2并导入状态...\n")
    coordinator2 = Coordinator(user_id="user_b")
    coordinator2.import_state(state)
    
    # 验证导入
    stats = coordinator2.interest_graph.get_statistics()
    print(f"✅ 导入系统状态:")
    print(f"   用户ID: {coordinator2.user_id}")
    print(f"   图谱节点: {stats['total_nodes']}")
    print(f"   图谱边数: {stats['total_edges']}\n")
    
    print("💡 提示: 这样可以在不同设备间同步学习进度")


if __name__ == '__main__':
    try:
        example_build_knowledge_graph()
        example_query_context()
        example_evolve_system()
        example_export_import()
        
        print("\n" + "="*80)
        print("✨ 所有示例执行完成！")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
