#!/usr/bin/env python3
"""
示例3: 高级用法 - API 集成
演示如何在自己的应用中集成知识搜索系统
"""

from coordinator import Coordinator
from search_engine import SearchEngine
from device_manager import get_device_manager


def example_integrate_with_app():
    """示例：在应用中集成知识搜索"""
    
    print("\n" + "="*80)
    print("示例1: 在应用中集成知识搜索")
    print("="*80 + "\n")
    
    print("假设你有一个教育应用，想集成知识搜索功能：\n")
    
    # 初始化系统
    coordinator = Coordinator(user_id="app_user_1")
    
    # 模拟用户查询
    user_queries = [
        {"question": "什么是面向对象编程？", "topic": "编程"},
        {"question": "OOP的好处是什么？", "topic": "编程"},
        {"question": "如何设计类和对象？", "topic": "设计"}
    ]
    
    print("📚 处理用户问题:\n")
    
    for i, item in enumerate(user_queries, 1):
        question = item["question"]
        topic = item["topic"]
        
        print(f"{i}. 主题: {topic}")
        print(f"   问题: {question}")
        
        # 执行查询
        result = coordinator.process_query(question)
        
        # 从结果中提取有用信息
        response = {
            "question": question,
            "topic": topic,
            "answer": result['summary'][:150] + "...",
            "confidence": result.get('evaluation', {}).get('overall_score', 0),
            "sources": len(result.get('search_results', []))
        }
        
        print(f"   ✅ 答案: {response['answer']}")
        print(f"   📊 置信度: {response['confidence']:.2f}")
        print(f"   📖 数据源: {response['sources']} 个\n")


def example_custom_search():
    """示例：自定义搜索引擎使用"""
    
    print("\n" + "="*80)
    print("示例2: 直接使用搜索引擎")
    print("="*80 + "\n")
    
    search_engine = SearchEngine()
    
    print("🔍 执行搜索:\n")
    
    # 执行搜索
    query = "人工智能的发展历史"
    results = search_engine.search(query, max_results=3)
    
    print(f"查询: {query}")
    print(f"找到 {len(results)} 条结果:\n")
    
    for i, result in enumerate(results, 1):
        print(f"{i}. 标题: {result['title'][:50]}")
        print(f"   摘要: {result['snippet'][:100]}...")
        print(f"   链接: {result['link'][:50]}...\n")


def example_batch_processing():
    """示例：批量处理多个查询"""
    
    print("\n" + "="*80)
    print("示例3: 批量处理查询")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="batch_processor")
    
    # 一批相关的查询
    topics = {
        "Web开发": [
            "什么是HTML？",
            "CSS的作用是什么？",
            "JavaScript基础"
        ],
        "数据库": [
            "SQL基础",
            "NoSQL数据库",
            "数据库设计"
        ]
    }
    
    print("📊 批量处理查询结果:\n")
    
    results_summary = {}
    
    for topic, queries in topics.items():
        print(f"主题: {topic}")
        print("-" * 40)
        
        topic_results = []
        
        for query in queries:
            result = coordinator.process_query(query)
            score = result.get('evaluation', {}).get('overall_score', 0)
            
            topic_results.append({
                "query": query,
                "score": score,
                "status": "✅" if score > 0.5 else "⚠️"
            })
            
            print(f"  {topic_results[-1]['status']} {query}: {score:.2f}/1.0")
        
        # 计算主题平均分
        avg_score = sum(r['score'] for r in topic_results) / len(topic_results)
        results_summary[topic] = {
            "queries": len(topic_results),
            "avg_score": avg_score
        }
        
        print(f"  📈 平均评分: {avg_score:.2f}\n")
    
    print("📋 总结:")
    print("-" * 40)
    for topic, summary in results_summary.items():
        print(f"{topic}: {summary['queries']} 个查询, 平均分 {summary['avg_score']:.2f}")


def example_adaptive_learning():
    """示例：自适应学习"""
    
    print("\n" + "="*80)
    print("示例4: 自适应学习流程")
    print("="*80 + "\n")
    
    coordinator = Coordinator(user_id="adaptive_learner")
    
    print("模拟学习者的学习过程:\n")
    
    # 学习循环
    learning_sequence = [
        {
            "query": "什么是回归？",
            "feedback": "清晰明白，谢谢",
            "satisfaction": 0.9
        },
        {
            "query": "线性回归的原理",
            "feedback": "需要更多数学推导",
            "satisfaction": 0.6
        },
        {
            "query": "线性回归的数学基础",
            "feedback": "完美！",
            "satisfaction": 0.95
        }
    ]
    
    for i, item in enumerate(learning_sequence, 1):
        print(f"步骤 {i}: {item['query']}")
        
        # 执行查询
        result = coordinator.process_query(item['query'])
        
        # 提供反馈
        print(f"  用户反馈: {item['feedback']}")
        coordinator.process_user_feedback(item['feedback'])
        
        # 显示评分
        score = result.get('evaluation', {}).get('overall_score', 0)
        print(f"  系统评分: {score:.2f}")
        print(f"  用户满意度: {item['satisfaction']:.2f}\n")
    
    # 显示学习进度
    stats = coordinator.get_system_performance()
    print("📈 学习进度:")
    print(f"  总查询数: {stats['total_queries']}")
    print(f"  平均满意度: {stats['average_satisfaction']:.2f}")
    print(f"  系统自我改进次数: {stats['average_refinements']:.2f}")


def example_device_aware():
    """示例：设备感知的推理"""
    
    print("\n" + "="*80)
    print("示例5: 设备感知的推理")
    print("="*80 + "\n")
    
    # 获取设备信息
    device_manager = get_device_manager()
    device_info = device_manager.get_device_info()
    
    print("🖥️ 设备信息:")
    print(f"  设备类型: {device_info['device_type']}")
    print(f"  设备名称: {device_info['device_name']}")
    print(f"  是否可用: {'是' if device_info['available'] else '否'}\n")
    
    print("💡 系统会根据设备能力自动优化性能:\n")
    
    coordinator = Coordinator(user_id="device_aware_user")
    
    # 执行查询
    query = "什么是迁移学习？"
    print(f"执行查询: {query}")
    print(f"使用设备: {device_info['device_name']}\n")
    
    result = coordinator.process_query(query)
    
    print("✅ 推理完成")
    print(f"  处理时间: {result.get('search_results', [{}])[0].get('time', 'N/A')}")


if __name__ == '__main__':
    try:
        example_integrate_with_app()
        example_custom_search()
        example_batch_processing()
        example_adaptive_learning()
        example_device_aware()
        
        print("\n" + "="*80)
        print("✨ 所有示例执行完成！")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
