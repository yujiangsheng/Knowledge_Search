#!/usr/bin/env python3
"""
示例1: 基础使用 - 简单的搜索和总结
演示最基本的功能：搜索、总结、评估
"""

from coordinator import Coordinator


def example_basic_search():
    """示例：基础搜索和总结"""
    
    print("\n" + "="*80)
    print("示例1: 基础搜索和总结")
    print("="*80 + "\n")
    
    # 创建协调器
    coordinator = Coordinator(user_id="user1")
    
    # 执行一个简单的查询
    query = "什么是人工智能？"
    print(f"📝 查询: {query}\n")
    
    # 处理查询
    result = coordinator.process_query(query)
    
    # 显示结果
    print("✅ 搜索结果:")
    print(f"   找到 {len(result['search_results'])} 条结果\n")
    
    print("📚 智能总结:")
    print(f"   {result['summary'][:200]}...\n")
    
    print("⭐ 评估分数:")
    evaluation = result.get('evaluation', {})
    print(f"   总体评分: {evaluation.get('overall_score', 0):.2f}/1.0")
    print(f"   满意度: {evaluation.get('satisfaction', 0):.2f}")
    print(f"   清晰度: {evaluation.get('clarity', 0):.2f}")
    print(f"   准确度: {evaluation.get('accuracy', 0):.2f}")
    print(f"   完整度: {evaluation.get('completeness', 0):.2f}\n")


def example_multiple_queries():
    """示例：执行多个查询"""
    
    print("\n" + "="*80)
    print("示例2: 多个连续查询")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="user2")
    
    queries = [
        "什么是机器学习？",
        "深度学习和机器学习的区别",
        "神经网络的工作原理"
    ]
    
    results = []
    
    for i, query in enumerate(queries, 1):
        print(f"\n[{i}/{len(queries)}] 查询: {query}")
        print("-" * 60)
        
        result = coordinator.process_query(query)
        results.append(result)
        
        # 显示简洁结果
        score = result.get('evaluation', {}).get('overall_score', 0)
        print(f"   评分: {score:.2f}/1.0")
        print(f"   结果: ✅ 完成" if score > 0.5 else "   结果: ⚠️ 质量较低")
    
    print("\n" + "="*80)
    print(f"✅ 完成 {len(results)} 个查询")
    print("="*80)


def example_with_feedback():
    """示例：带反馈的查询"""
    
    print("\n" + "="*80)
    print("示例3: 带用户反馈的查询")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="user3")
    
    # 第一次查询
    query1 = "什么是区块链？"
    print(f"📝 第一次查询: {query1}\n")
    result1 = coordinator.process_query(query1)
    print(f"   答案: {result1['summary'][:150]}...\n")
    
    # 用户反馈
    feedback = "答案很好，但希望有更多关于应用场景的内容"
    print(f"💬 用户反馈: {feedback}\n")
    coordinator.process_user_feedback(feedback)
    
    # 第二次查询（系统会根据反馈改进）
    query2 = "区块链的实际应用有哪些？"
    print(f"📝 第二次查询: {query2}\n")
    result2 = coordinator.process_query(query2)
    print(f"   答案: {result2['summary'][:150]}...\n")
    
    print("✅ 系统根据用户反馈进行了改进")


def example_with_statistics():
    """示例：查看统计信息"""
    
    print("\n" + "="*80)
    print("示例4: 查看系统统计")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="user4")
    
    # 执行多个查询以获得统计数据
    queries = [
        "什么是Python？",
        "Python有什么优势？",
        "如何学习Python？"
    ]
    
    for query in queries:
        coordinator.process_query(query)
    
    # 获取系统性能统计
    stats = coordinator.get_system_performance()
    
    print("📊 系统性能统计:")
    print(f"   总查询数: {stats['total_queries']}")
    print(f"   平均满意度: {stats['average_satisfaction']:.2f}")
    print(f"   平均精化次数: {stats['average_refinements']:.2f}\n")
    
    # 获取图谱统计
    graph_stats = coordinator.interest_graph.get_statistics()
    print("📈 兴趣图谱统计:")
    print(f"   知识节点数: {graph_stats['total_nodes']}")
    print(f"   知识关系数: {graph_stats['total_edges']}")
    print(f"   图密度: {graph_stats['graph_density']:.3f}\n")
    
    if graph_stats['top_nodes']:
        print("🏆 最重要的兴趣词:")
        for node in graph_stats['top_nodes']:
            print(f"   • {node['name']}: 重要性 {node['importance']:.2f}")


if __name__ == '__main__':
    try:
        example_basic_search()
        example_multiple_queries()
        example_with_feedback()
        example_with_statistics()
        
        print("\n" + "="*80)
        print("✨ 所有示例执行完成！")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
