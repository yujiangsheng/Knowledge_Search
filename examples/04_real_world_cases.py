#!/usr/bin/env python3
"""
示例4: 实际应用案例
展示真实场景中的使用方式
"""

from coordinator import Coordinator


def example_educational_assistant():
    """案例1：教育助手"""
    
    print("\n" + "="*80)
    print("案例1: 在线教育助手")
    print("="*80 + "\n")
    
    print("""
场景: 一个在线教育平台为学生提供智能答疑服务
功能: 实时回答学生问题，追踪学习进度，个性化推荐
    """)
    
    coordinator = Coordinator(user_id="student_alice")
    
    # 学生的学习轨迹
    student_journey = [
        {"question": "如何理解变量作用域？", "subject": "编程"},
        {"question": "Python中的闭包是什么？", "subject": "编程"},
        {"question": "装饰器模式如何应用？", "subject": "设计模式"},
        {"question": "如何优化递归性能？", "subject": "算法"}
    ]
    
    print("学生的学习轨迹:\n")
    
    for i, item in enumerate(student_journey, 1):
        question = item["question"]
        subject = item["subject"]
        
        print(f"{i}. [{subject}] {question}")
        result = coordinator.process_query(question)
        
        score = result.get('evaluation', {}).get('overall_score', 0)
        status = "✅ 满意" if score > 0.7 else "⚠️ 需要改进"
        print(f"   {status} (评分: {score:.2f})\n")
    
    # 显示学习进度
    print("\n学习进度分析:")
    stats = coordinator.get_system_performance()
    graph_stats = coordinator.interest_graph.get_statistics()
    
    print(f"  • 总提问数: {stats['total_queries']}")
    print(f"  • 知识点数: {graph_stats['total_nodes']}")
    print(f"  • 知识关系: {graph_stats['total_edges']}")
    print(f"  • 平均满意度: {stats['average_satisfaction']:.2f}\n")


def example_technical_support():
    """案例2：技术支持系统"""
    
    print("\n" + "="*80)
    print("案例2: 技术支持系统")
    print("="*80 + "\n")
    
    print("""
场景: 企业的技术支持部门使用智能搜索处理用户问题
功能: 快速查找解决方案，积累知识库，提高效率
    """)
    
    coordinator = Coordinator(user_id="support_agent")
    
    # 常见支持问题
    support_tickets = [
        "如何重置忘记的密码？",
        "应用程序启动时出现错误",
        "如何备份我的数据？",
        "如何联系技术支持？",
        "系统无法连接到网络"
    ]
    
    print("处理支持工单:\n")
    
    resolved_count = 0
    for i, ticket in enumerate(support_tickets, 1):
        print(f"[工单 #{i}] {ticket}")
        
        result = coordinator.process_query(ticket)
        
        score = result.get('evaluation', {}).get('overall_score', 0)
        if score > 0.6:
            print(f"  ✅ 已解决 (置信度: {score:.2f})")
            resolved_count += 1
        else:
            print(f"  ❓ 需要人工处理 (置信度: {score:.2f})")
        
        print()
    
    print(f"处理结果: {resolved_count}/{len(support_tickets)} 个工单自动解决")
    print(f"效率提升: {resolved_count/len(support_tickets)*100:.1f}%\n")


def example_research_assistant():
    """案例3：研究助手"""
    
    print("\n" + "="*80)
    print("案例3: 研究论文助手")
    print("="*80 + "\n")
    
    print("""
场景: 研究人员使用系统进行文献搜索和知识整理
功能: 快速获取相关研究，构建知识框架，发现研究方向
    """)
    
    coordinator = Coordinator(user_id="researcher_bob")
    
    # 研究主题探索
    research_topics = [
        "深度学习在计算机视觉中的应用",
        "CNN的工作原理",
        "图像分类的最新方法",
        "目标检测框架",
        "语义分割技术"
    ]
    
    print("探索研究主题:\n")
    
    for i, topic in enumerate(research_topics, 1):
        print(f"{i}. {topic}")
        
        result = coordinator.process_query(topic)
        score = result.get('evaluation', {}).get('overall_score', 0)
        
        # 简化展示
        print(f"   相关度: {'高' if score > 0.7 else '中' if score > 0.5 else '低'}")
        print(f"   评分: {score:.2f}\n")
    
    # 显示知识框架
    print("\n知识框架:")
    graph_data = coordinator.interest_graph.export()
    nodes = graph_data.get('nodes', {})
    
    print(f"  • 核心概念: {len(nodes)} 个")
    
    if nodes:
        top_nodes = sorted(
            nodes.items(),
            key=lambda x: x[1]['importance_score'],
            reverse=True
        )[:3]
        
        print(f"  • 主要概念:")
        for name, node in top_nodes:
            print(f"    - {name} (重要性: {node['importance_score']:.2f})\n")


def example_knowledge_base_building():
    """案例4: 构建知识库"""
    
    print("\n" + "="*80)
    print("案例4: 企业知识库构建")
    print("="*80 + "\n")
    
    print("""
场景: 企业整理内部知识，建立可搜索的知识库
功能: 组织知识，建立关联，快速检索
    """)
    
    coordinator = Coordinator(user_id="kb_manager")
    
    # 知识库主题
    kb_topics = {
        "产品信息": [
            "我们的产品有什么特性？",
            "产品的定价模式是什么？",
            "产品支持哪些集成？"
        ],
        "技术信息": [
            "系统架构是什么？",
            "API文档在哪里？",
            "如何部署系统？"
        ],
        "最佳实践": [
            "如何优化性能？",
            "安全性考虑有哪些？",
            "数据备份的最佳实践"
        ]
    }
    
    print("构建知识库:\n")
    
    total_articles = 0
    category_stats = {}
    
    for category, questions in kb_topics.items():
        print(f"📚 {category}")
        print("-" * 40)
        
        for question in questions:
            result = coordinator.process_query(question)
            score = result.get('evaluation', {}).get('overall_score', 0)
            
            print(f"  • {question}")
            print(f"    质量评分: {score:.2f}")
            
            total_articles += 1
        
        category_stats[category] = len(questions)
        print()
    
    print(f"\n知识库统计:")
    print(f"  • 总文章数: {total_articles}")
    
    for category, count in category_stats.items():
        print(f"  • {category}: {count} 篇")
    
    # 显示知识关系
    graph_stats = coordinator.interest_graph.get_statistics()
    print(f"\n  • 知识概念: {graph_stats['total_nodes']} 个")
    print(f"  • 概念关系: {graph_stats['total_edges']} 条")
    print(f"  • 知识网密度: {graph_stats['graph_density']:.3f}\n")


def example_continuous_improvement():
    """案例5: 持续改进"""
    
    print("\n" + "="*80)
    print("案例5: 系统的持续改进")
    print("="*80 + "\n")
    
    print("""
场景: 系统在使用过程中不断学习和改进
功能: 记录反馈，优化算法，提升质量
    """)
    
    coordinator = Coordinator(user_id="improving_system")
    
    # 模拟一个改进周期
    improvement_cycles = [
        {
            "phase": "初始阶段",
            "query": "什么是微服务架构？",
            "feedback": "还可以，希望有更多实例",
            "expected_improvement": True
        },
        {
            "phase": "学习阶段",
            "query": "微服务的优点和缺点",
            "feedback": "非常好，实例很有帮助",
            "expected_improvement": True
        },
        {
            "phase": "成熟阶段",
            "query": "如何实现微服务通信？",
            "feedback": "完美！",
            "expected_improvement": False
        }
    ]
    
    print("改进周期:\n")
    
    scores_history = []
    
    for cycle in improvement_cycles:
        print(f"📊 {cycle['phase']}")
        print(f"   问题: {cycle['query']}")
        
        result = coordinator.process_query(cycle['query'])
        score = result.get('evaluation', {}).get('overall_score', 0)
        scores_history.append(score)
        
        print(f"   反馈: {cycle['feedback']}")
        coordinator.process_user_feedback(cycle['feedback'])
        
        print(f"   系统评分: {score:.2f}")
        
        if len(scores_history) > 1:
            improvement = scores_history[-1] - scores_history[-2]
            direction = "⬆️ 改进" if improvement > 0 else "⬇️ 下降" if improvement < 0 else "➡️ 持平"
            print(f"   趋势: {direction} ({improvement:+.2f})")
        
        print()
    
    print("改进总结:")
    print(f"  • 初始评分: {scores_history[0]:.2f}")
    print(f"  • 最终评分: {scores_history[-1]:.2f}")
    print(f"  • 总体改进: {scores_history[-1] - scores_history[0]:+.2f}")
    print(f"  • 改进率: {(scores_history[-1] - scores_history[0])/scores_history[0]*100:+.1f}%\n")


if __name__ == '__main__':
    try:
        example_educational_assistant()
        example_technical_support()
        example_research_assistant()
        example_knowledge_base_building()
        example_continuous_improvement()
        
        print("\n" + "="*80)
        print("✨ 所有案例演示完成！")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
