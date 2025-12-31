"""
快速演示 - 不需要模型下载的轻量级演示

这个演示展示了系统的基本组件和功能，不需要下载Qwen模型。
适合快速验证和理解系统架构。
"""

import logging
from typing import Dict, Any

logging.basicConfig(level=logging.INFO, format='%(message)s')


def print_demo_header(text: str):
    """打印演示标题"""
    print(f"\n{'='*80}")
    print(f"{text.center(80)}")
    print(f"{'='*80}\n")


def demo_search_engine():
    """演示1: 搜索引擎功能"""
    print_demo_header("演示1️⃣  - 搜索引擎功能")
    
    try:
        from search_engine import get_search_engine
        
        engine = get_search_engine()
        
        print("🔍 执行搜索: '什么是Python'")
        print("-" * 80)
        
        results = engine.search("什么是Python", max_results=3)
        
        if results:
            print(f"✅ 搜索成功，找到 {len(results)} 条结果\n")
            
            for i, result in enumerate(results, 1):
                print(f"{i}. 标题: {result['title']}")
                print(f"   摘要: {result['snippet'][:80]}...")
                print()
        else:
            print("⚠️  没有找到结果\n")
            
        # 演示缓存
        print("测试缓存功能...")
        print("-" * 80)
        results2 = engine.search("什么是Python", max_results=3)
        print("✅ 第二次搜索使用缓存（应该更快）\n")
        
    except Exception as e:
        print(f"❌ 演示失败: {e}\n")


def demo_interest_graph():
    """演示2: 兴趣图谱功能"""
    print_demo_header("演示2️⃣  - 用户兴趣图谱")
    
    try:
        from interest_graph import InterestGraph
        
        print("构建用户兴趣图谱...")
        print("-" * 80)
        
        graph = InterestGraph("demo_user")
        
        # 添加查询
        queries = [
            ("机器学习", 0.8),
            ("深度学习", 0.85),
            ("神经网络 深度学习", 0.9),
            ("自然语言处理", 0.7),
        ]
        
        for query, satisfaction in queries:
            graph.add_query(query, search_results_count=5, user_satisfaction=satisfaction)
            print(f"✅ 添加查询: '{query}' (满意度: {satisfaction})")
        
        print()
        
        # 显示统计信息
        stats = graph.get_statistics()
        print(f"图谱统计:")
        print(f"  • 节点数: {stats['total_nodes']}")
        print(f"  • 边数: {stats['total_edges']}")
        print(f"  • 平均重要性: {stats['avg_importance']:.2f}")
        print(f"  • 图密度: {stats['graph_density']:.3f}")
        
        print()
        
        # 获取相关词
        related = graph.get_related_terms("机器学习", top_k=5)
        if related:
            print(f"与'机器学习'相关的词:")
            for term in related:
                print(f"  • {term}")
        
        print()
        
        # 显示顶级节点
        if stats['top_nodes']:
            print(f"顶级兴趣词:")
            for node in stats['top_nodes']:
                print(f"  • {node['name']}: 重要性={node['importance']:.2f}")
        
        print()
        
    except Exception as e:
        print(f"❌ 演示失败: {e}\n")


def demo_agent_b_evaluation():
    """演示3: 智能体B的评估功能"""
    print_demo_header("演示3️⃣  - 智能体B评估功能")
    
    try:
        from agent_b import AgentB
        
        print("智能体B用于评估搜索结果质量")
        print("-" * 80)
        
        agent_b = AgentB()
        
        # 模拟搜索结果
        mock_results = [
            {
                'title': '机器学习完全指南',
                'snippet': '机器学习是人工智能的一个分支...',
                'url': 'http://example.com/ml'
            },
            {
                'title': '深度学习基础教程',
                'snippet': '深度学习是机器学习的子领域...',
                'url': 'http://example.com/dl'
            },
            {
                'title': '神经网络入门',
                'snippet': '神经网络是深度学习的基础...',
                'url': 'http://example.com/nn'
            }
        ]
        
        mock_summary = """
        机器学习是人工智能的核心技术。它通过让计算机从数据中学习规律，
        而不是被显式地编程，来实现智能行为。机器学习包括监督学习、无监督学习
        和强化学习等多个分支。深度学习是机器学习的一个重要方向，使用多层神经网络
        来学习数据的复杂表示。
        """
        
        print("评估查询: '什么是机器学习'")
        print("-" * 80)
        
        evaluation = agent_b.evaluate_result(
            query="什么是机器学习",
            search_results=mock_results,
            summary=mock_summary,
            user_feedback="很好的答案，清晰而详细"
        )
        
        print(f"✅ 评估完成\n")
        print(f"评估结果:")
        print(f"  • 满意度: {evaluation.satisfaction:.2f}")
        print(f"  • 清晰度: {evaluation.clarity:.2f}")
        print(f"  • 准确度: {evaluation.accuracy:.2f}")
        print(f"  • 完整度: {evaluation.completeness:.2f}")
        print(f"  • 总体评分: {evaluation.overall_score:.2f}")
        
        if evaluation.issues:
            print(f"\n识别的问题:")
            for issue in evaluation.issues:
                print(f"  • {issue}")
        
        if evaluation.suggestions:
            print(f"\n改进建议:")
            for suggestion in evaluation.suggestions:
                print(f"  • {suggestion}")
        
        print()
        
    except Exception as e:
        print(f"❌ 演示失败: {e}\n")


def demo_device_management():
    """演示4: 设备管理功能"""
    print_demo_header("演示4️⃣  - 设备管理")
    
    try:
        from device_manager import get_device_manager
        
        print("检测可用的计算设备...")
        print("-" * 80)
        
        dm = get_device_manager()
        info = dm.get_device_info()
        
        print(f"✅ 设备检测完成\n")
        print(f"当前设备信息:")
        print(f"  • 设备类型: {info['device_type']}")
        print(f"  • 设备名称: {info['device_name']}")
        
        if info['device_type'] == 'cuda':
            print(f"  • GPU数量: {info['gpu_count']}")
            print(f"  • GPU总内存: {info['gpu_memory_total']:.2f}GB")
        
        print()
        
    except Exception as e:
        print(f"❌ 演示失败: {e}\n")


def demo_config():
    """演示5: 配置系统"""
    print_demo_header("演示5️⃣  - 配置管理")
    
    try:
        from config import get_config
        
        print("系统配置信息（摘要）")
        print("-" * 80)
        
        config = get_config()
        
        print(f"✅ 已加载配置\n")
        
        # 显示关键配置
        sections = {
            'device': '设备配置',
            'search': '搜索配置',
            'evaluation': '评估配置',
            'interest_graph': '兴趣图谱配置',
        }
        
        for key, label in sections.items():
            if key in config:
                print(f"{label}:")
                for k, v in list(config[key].items())[:3]:
                    print(f"  • {k}: {v}")
                print()
        
    except Exception as e:
        print(f"❌ 演示失败: {e}\n")


def demo_complete_workflow():
    """演示6: 完整工作流（如果模型可用）"""
    print_demo_header("演示6️⃣  - 完整工作流（可选）")
    
    print("这个演示展示完整的查询工作流。")
    print("需要网络连接和Qwen模型（首次运行需要下载）。\n")
    
    try:
        from coordinator import Coordinator
        import time
        
        print("初始化协调器...")
        coordinator = Coordinator("quick_demo")
        print("✅ 协调器已初始化\n")
        
        query = "Python编程有什么优势？"
        print(f"执行查询: '{query}'")
        print("-" * 80)
        
        print("⏳ 正在搜索和评估（这可能需要一些时间）...")
        start_time = time.time()
        
        result = coordinator.process_query(query, max_search_results=2)
        
        elapsed = time.time() - start_time
        
        print(f"✅ 查询完成，耗时: {elapsed:.1f}秒\n")
        
        print(f"总结（摘要）:")
        summary = result['summary']
        if len(summary) > 200:
            print(f"  {summary[:200]}...\n")
        else:
            print(f"  {summary}\n")
        
        evaluation = result['evaluation']
        print(f"评估评分: {evaluation['overall_score']:.2f}/1.0")
        print(f"是否精化: {'是' if result['was_refined'] else '否'}\n")
        
    except Exception as e:
        print(f"⚠️  完整工作流演示失败: {e}")
        print("这可能是因为网络问题或模型未下载。")
        print("请确保网络连接正常，然后运行: python main.py\n")


def main():
    """主演示函数"""
    print("\n" + "="*80)
    print("知识搜索双智能体系统 - 快速演示".center(80))
    print("="*80)
    print("\n这个演示展示了系统的各个核心组件。\n")
    
    # 运行各个演示
    demos = [
        ("搜索引擎", demo_search_engine),
        ("兴趣图谱", demo_interest_graph),
        ("评估模块", demo_agent_b_evaluation),
        ("设备管理", demo_device_management),
        ("配置管理", demo_config),
        ("完整工作流", demo_complete_workflow),
    ]
    
    for i, (name, demo_func) in enumerate(demos, 1):
        try:
            demo_func()
        except Exception as e:
            print(f"❌ {name}演示异常: {e}\n")
        
        # 演示之间稍微延迟
        if i < len(demos):
            import time
            time.sleep(0.5)
    
    # 最终总结
    print("="*80)
    print("演示完成！".center(80))
    print("="*80)
    print("\n✨ 系统组件演示总结:")
    print("  1. ✅ 搜索引擎 - 可执行网络搜索")
    print("  2. ✅ 兴趣图谱 - 可构建知识网络")
    print("  3. ✅ 评估模块 - 可评估结果质量")
    print("  4. ✅ 设备管理 - 可检测计算设备")
    print("  5. ✅ 配置系统 - 可管理系统参数")
    print("  6. ⚡ 完整工作流 - 如果网络可用\n")
    
    print("📚 接下来的步骤:")
    print("  • 运行交互式界面: python main.py")
    print("  • 运行完整演示: python demo.py")
    print("  • 查看文档: 查阅README.md或其他.md文件\n")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  演示被中断\n")
    except Exception as e:
        print(f"\n❌ 演示失败: {e}\n")
