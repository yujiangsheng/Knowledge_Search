"""
知识搜索系统 - 完整Demo演示

这个脚本演示了整个知识搜索双智能体系统的完整功能：
  1. 智能体A执行搜索和总结
  2. 智能体B评估结果质量
  3. 系统自动精化低质量结果
  4. 用户兴趣图谱动态构建
  5. 系统自我改进和演化
  
运行此demo需要网络连接，首次运行会下载Qwen模型（约1.5GB）
"""

import logging
import sys
from typing import Dict, Any

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 设置颜色输出（用于美化终端输出）
class Colors:
    """终端颜色代码"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header(text: str):
    """打印带格式的标题"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(80)}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.ENDC}\n")


def print_section(text: str):
    """打印带格式的小标题"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}➤ {text}{Colors.ENDC}")
    print(f"{Colors.BLUE}{'-'*80}{Colors.ENDC}")


def print_success(text: str):
    """打印成功消息"""
    print(f"{Colors.GREEN}✅ {text}{Colors.ENDC}")


def print_info(text: str):
    """打印信息消息"""
    print(f"{Colors.CYAN}ℹ️  {text}{Colors.ENDC}")


def print_warning(text: str):
    """打印警告消息"""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.ENDC}")


def print_error(text: str):
    """打印错误消息"""
    print(f"{Colors.RED}❌ {text}{Colors.ENDC}")


def display_search_results(results: Dict[str, Any]):
    """展示智能体A用来回答问题的搜索结果"""
    print_section("🔍 智能体A的搜索结果（用于回答问题）")
    
    search_results = results.get('search_results', [])
    if not search_results:
        print_warning("未找到相关搜索结果")
        return
    
    print_info(f"找到 {len(search_results)} 条相关信息\n")
    
    for i, result in enumerate(search_results, 1):
        print(f"{Colors.BOLD}[搜索结果 {i}]{Colors.ENDC}")
        print(f"  {Colors.BOLD}标题:{Colors.ENDC} {result.get('title', 'N/A')}")
        print(f"  {Colors.BOLD}来源:{Colors.ENDC} {result.get('source', 'N/A')}")
        print(f"  {Colors.BOLD}摘要:{Colors.ENDC}")
        snippet = result.get('snippet', 'N/A')
        # 如果摘要较长，分行显示
        if len(snippet) > 100:
            print(f"    {snippet[:150]}...")
        else:
            print(f"    {snippet}")
        print()


def display_summary(results: Dict[str, Any]):
    """展示AI智能体A生成的答案"""
    print_section("💡 智能体A的答案")
    
    summary = results.get('summary', '')
    if summary:
        # 美化输出，分段显示
        lines = summary.split('\n')
        for line in lines:
            if line.strip():
                print(f"{Colors.BOLD}{line}{Colors.ENDC}")
        print_success("智能体A已生成答案")
    else:
        print_warning("智能体A未能生成答案，可能是由于网络或模型问题")


def display_evaluation(results: Dict[str, Any]):
    """展示评估结果"""
    print_section("⭐ 评估和改进建议")
    
    evaluation = results.get('evaluation', {})
    
    # 显示各项评分
    scores = {
        '总体评分': evaluation.get('overall_score', 0),
        '满意度': evaluation.get('satisfaction', 0),
        '清晰度': evaluation.get('clarity', 0),
        '准确度': evaluation.get('accuracy', 0),
        '完整度': evaluation.get('completeness', 0),
    }
    
    for name, score in scores.items():
        score_color = Colors.GREEN if score >= 0.7 else Colors.YELLOW if score >= 0.5 else Colors.RED
        bar = "█" * int(score * 20) + "░" * (20 - int(score * 20))
        print(f"{name:8}: {score_color}{bar}{Colors.ENDC} {score:.2f}")
    
    # 显示问题
    issues = evaluation.get('issues', [])
    if issues:
        print(f"\n{Colors.YELLOW}识别的问题:{Colors.ENDC}")
        for issue in issues:
            print(f"  • {issue}")
    
    # 显示建议
    suggestions = evaluation.get('suggestions', [])
    if suggestions:
        print(f"\n{Colors.GREEN}改进建议:{Colors.ENDC}")
        for suggestion in suggestions:
            print(f"  • {suggestion}")
    
    # 显示是否被精化
    if results.get('was_refined'):
        print(f"\n{Colors.GREEN}✓ 结果已精化 (精化次数: {results.get('refinement_count', 0)}){Colors.ENDC}")


def display_interest_graph_info(coordinator):
    """显示用户兴趣图谱信息"""
    print_section("🧠 用户兴趣图谱分析")
    
    stats = coordinator.interest_graph.get_statistics()
    
    print(f"  {Colors.BOLD}节点数:{Colors.ENDC} {stats['total_nodes']}")
    print(f"  {Colors.BOLD}边数:{Colors.ENDC} {stats['total_edges']}")
    print(f"  {Colors.BOLD}平均重要性:{Colors.ENDC} {stats['avg_importance']:.2f}")
    print(f"  {Colors.BOLD}图密度:{Colors.ENDC} {stats['graph_density']:.3f}")
    
    # 显示顶级兴趣词
    if stats.get('top_nodes'):
        print(f"\n  {Colors.BOLD}🏆 顶级兴趣词:{Colors.ENDC}")
        for node in stats['top_nodes']:
            print(f"    • {node['name']}: 重要性={node['importance']:.2f}, 频率={node['frequency']}")


def display_performance_metrics(coordinator):
    """显示系统性能指标"""
    print_section("📊 系统性能指标")
    
    perf = coordinator.get_system_performance()
    
    print(f"  {Colors.BOLD}总查询数:{Colors.ENDC} {perf['total_queries']}")
    print(f"  {Colors.BOLD}平均满意度:{Colors.ENDC} {perf['average_satisfaction']:.2f}")
    print(f"  {Colors.BOLD}平均精化次数:{Colors.ENDC} {perf['average_refinements']:.2f}")
    
    # 显示质量趋势
    if perf.get('quality_trend'):
        print(f"\n  {Colors.BOLD}质量趋势 (最近5个查询):{Colors.ENDC}")
        for i, score in enumerate(perf['quality_trend'][-5:], 1):
            bar = "█" * int(score * 20) + "░" * (20 - int(score * 20))
            print(f"    查询{i}: {bar} {score:.2f}")


def demo_query_sequence():
    """演示一系列相关的查询，展示系统学习能力"""
    print_header("🤖 知识搜索双智能体系统 - 完整演示")
    
    print(f"{Colors.CYAN}本演示将展示：")
    print(f"  1. 智能体A执行网络搜索和文本总结")
    print(f"  2. 智能体B评估结果质量")
    print(f"  3. 自动精化低质量结果")
    print(f"  4. 构建用户兴趣图谱")
    print(f"  5. 系统自我改进和演化{Colors.ENDC}\n")
    
    # 导入必要的模块
    try:
        from coordinator import Coordinator
        print_success("✓ 所有模块已成功导入")
    except ImportError as e:
        print_error(f"模块导入失败: {e}")
        print_info("请确保已安装所有依赖: pip install -r requirements.txt")
        return
    
    # 创建协调器
    print("\n初始化系统...")
    try:
        coordinator = Coordinator("demo_user")
        print_success("协调器已初始化")
    except Exception as e:
        print_error(f"初始化失败: {e}")
        return
    
    # 定义演示查询
    demo_queries = [
        ("什么是人工智能？", "基础概念查询"),
        ("机器学习和深度学习的区别是什么？", "对比类查询"),
        ("深度学习有哪些实际应用？", "应用领域查询"),
    ]
    
    # 执行查询
    for idx, (query, description) in enumerate(demo_queries, 1):
        print_header(f"查询 {idx}: {query}")
        print(f"{Colors.CYAN}{description}{Colors.ENDC}\n")
        
        try:
            print_info("正在执行搜索和评估...")
            
            # 执行查询
            result = coordinator.process_query(query, max_search_results=3)
            
            # 显示用户的问题
            print_section(f"👤 用户问题")
            print(f"{Colors.BOLD}{Colors.YELLOW}{query}{Colors.ENDC}\n")
            
            # 显示搜索结果
            display_search_results(result)
            
            # 显示智能体A的答案
            display_summary(result)
            
            # 显示评估
            display_evaluation(result)
            
            print_success(f"查询完成！评分: {result['evaluation']['overall_score']:.2f}/1.0")
            
        except Exception as e:
            print_error(f"查询执行失败: {e}")
            print_info(f"错误类型: {type(e).__name__}")
            continue
        
        # 短暂延迟避免API限制
        import time
        time.sleep(2)
    
    # 显示系统学习结果
    print_header("📈 系统学习和演化结果")
    
    # 显示兴趣图谱
    try:
        display_interest_graph_info(coordinator)
    except Exception as e:
        print_warning(f"无法显示兴趣图谱: {e}")
    
    # 显示性能指标
    try:
        display_performance_metrics(coordinator)
    except Exception as e:
        print_warning(f"无法显示性能指标: {e}")
    
    # 触发系统演化
    print_header("🔄 系统演化过程")
    try:
        print_info("执行系统演化...")
        evolution = coordinator.evolve()
        
        if evolution.get('status') == 'improved':
            print_success("系统演化成功！")
            
            # 显示演化报告
            print_section("演化报告")
            
            graph_info = evolution.get('graph_evolution', {})
            print(f"  {Colors.BOLD}图进化:{Colors.ENDC}")
            print(f"    • 节点数: {graph_info.get('nodes_count', 'N/A')}")
            print(f"    • 边数: {graph_info.get('edges_count', 'N/A')}")
            
            if graph_info.get('top_interests'):
                print(f"\n  {Colors.BOLD}顶级兴趣:(演化后){Colors.ENDC}")
                for item in graph_info.get('top_interests', []):
                    if isinstance(item, dict):
                        print(f"    • {item.get('name', 'N/A')}")
        else:
            print_warning("系统演化状态: " + evolution.get('status', 'unknown'))
    
    except Exception as e:
        print_warning(f"系统演化可能失败: {e}")
    
    # 显示最终总结
    print_header("📋 演示总结")
    
    try:
        total_queries = len(coordinator.conversation_history)
        perf = coordinator.get_system_performance()
        
        print(f"{Colors.CYAN}演示统计:{Colors.ENDC}")
        print(f"  • 执行查询数: {total_queries}")
        print(f"  • 平均满意度: {perf['average_satisfaction']:.2f}/1.0")
        print(f"  • 结果精化次数: {int(perf['average_refinements'] * total_queries)}")
        
        # 评估系统性能
        avg_score = perf['average_satisfaction']
        if avg_score >= 0.8:
            performance_rating = "🌟 优秀"
        elif avg_score >= 0.6:
            performance_rating = "⭐ 良好"
        else:
            performance_rating = "📊 改进中"
        
        print(f"  • 系统性能评级: {performance_rating}")
        
        # 显示图谱统计
        graph_stats = coordinator.interest_graph.get_statistics()
        print(f"\n{Colors.CYAN}兴趣图谱统计:{Colors.ENDC}")
        print(f"  • 构建的知识节点: {graph_stats['total_nodes']}")
        print(f"  • 发现的关系: {graph_stats['total_edges']}")
        print(f"  • 图密度: {graph_stats['graph_density']:.3f}")
        
        print(f"\n{Colors.GREEN}{Colors.BOLD}✨ 演示完成！{Colors.ENDC}")
        print(f"{Colors.CYAN}系统已构建用户兴趣图谱并不断学习。")
        print(f"下次查询时，系统会利用这个图谱优化搜索和改进结果质量。{Colors.ENDC}\n")
        
    except Exception as e:
        print_warning(f"无法显示最终总结: {e}")


def main():
    """主函数"""
    try:
        demo_query_sequence()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}演示被用户中断{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print_error(f"演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
