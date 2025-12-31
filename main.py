"""
主程序 - 用户交互接口和演示
"""
import logging
import json
from typing import Optional
import sys
from coordinator import Coordinator

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class KnowledgeSearchInterface:
    """知识搜索交互接口"""
    
    def __init__(self, user_id: str = "default"):
        logger.info(f"初始化知识搜索系统 (用户: {user_id})")
        self.coordinator = Coordinator(user_id)
        self.session_active = True
        self.commands = {
            'help': self.show_help,
            'query': self.process_query,
            'feedback': self.provide_feedback,
            'history': self.show_history,
            'stats': self.show_statistics,
            'graph': self.show_knowledge_graph,
            'evolve': self.trigger_evolution,
            'export': self.export_state,
            'import': self.import_state,
            'clear': self.clear_history,
            'quit': self.quit_session,
            'exit': self.quit_session,
        }
    
    def show_help(self, args: str = None):
        """显示帮助信息"""
        help_text = """
知识搜索智能体系统 - 命令帮助
================================

可用命令：
  query <查询>      - 执行知识搜索查询
  feedback <反馈>   - 对上一个查询提供反馈
  history          - 显示查询历史
  stats            - 显示系统统计信息
  graph            - 显示知识图谱可视化
  evolve           - 触发系统演化
  export           - 导出当前系统状态
  import <文件>    - 导入保存的系统状态
  clear            - 清除查询历史
  help             - 显示这个帮助信息
  quit/exit        - 退出系统

示例：
  > query 什么是人工智能？
  > feedback 答案很满意，信息详细完整
  > stats
  > evolve

================================
"""
        print(help_text)
    
    def process_query(self, query: str):
        """处理用户查询"""
        if not query:
            print("❌ 请提供查询内容")
            return
        
        try:
            print("\n🔍 正在搜索和分析...\n")
            result = self.coordinator.process_query(query)
            self._display_result(result)
            
        except Exception as e:
            logger.error(f"查询处理失败: {e}")
            print(f"❌ 处理失败: {e}")
    
    def _display_result(self, result: dict):
        """显示查询结果"""
        print("=" * 80)
        print(f"查询: {result['user_query']}")
        print("=" * 80)
        
        # 搜索结果
        print("\n📚 搜索结果:")
        print("-" * 80)
        for i, sr in enumerate(result['search_results'], 1):
            print(f"\n{i}. {sr['title']}")
            print(f"   来源: {sr['source']}")
            print(f"   链接: {sr['url']}")
            print(f"   摘要: {sr['snippet'][:100]}...")
        
        # 总结
        print("\n\n📝 智能总结:")
        print("-" * 80)
        print(result['summary'])
        
        # 评估
        print("\n\n⭐ 评估结果:")
        print("-" * 80)
        evaluation = result['evaluation']
        print(f"总体评分: {evaluation['overall_score']:.2f}/1.0")
        print(f"满意度: {evaluation['satisfaction']:.2f}")
        print(f"清晰度: {evaluation['clarity']:.2f}")
        print(f"准确度: {evaluation['accuracy']:.2f}")
        print(f"完整度: {evaluation['completeness']:.2f}")
        
        if evaluation['issues']:
            print(f"\n⚠️  识别的问题: {', '.join(evaluation['issues'])}")
        
        if evaluation['suggestions']:
            print(f"\n💡 改进建议:")
            for suggestion in evaluation['suggestions']:
                print(f"  • {suggestion}")
        
        # 精化信息
        if result['was_refined']:
            print(f"\n🔄 结果已精化 (精化次数: {result['refinement_count']})")
        
        print("\n" + "=" * 80)
    
    def provide_feedback(self, feedback: str):
        """提供反馈"""
        if not feedback:
            print("❌ 请提供反馈内容")
            return
        
        try:
            print("\n📊 处理反馈...\n")
            result = self.coordinator.process_user_feedback(feedback)
            
            print(f"✅ 反馈已处理")
            print(f"状态: {result.get('status')}")
            
            if 'improvement_report' in result:
                print(f"\n🚀 智能体B自我改进报告:")
                print(json.dumps(result['improvement_report'], indent=2, ensure_ascii=False))
            
        except Exception as e:
            logger.error(f"反馈处理失败: {e}")
            print(f"❌ 反馈处理失败: {e}")
    
    def show_history(self, args: str = None):
        """显示查询历史"""
        history = self.coordinator.conversation_history
        
        if not history:
            print("📭 没有查询历史")
            return
        
        print("\n📜 查询历史:")
        print("-" * 80)
        for i, turn in enumerate(history[-10:], 1):  # 显示最近10个
            print(f"\n{i}. [{turn.turn_id}] {turn.user_query}")
            if turn.agent_b_evaluation:
                print(f"   评分: {turn.agent_b_evaluation.overall_score:.2f}")
            if turn.user_feedback:
                print(f"   反馈: {turn.user_feedback}")
        
        print("\n" + "-" * 80)
        print(f"总共 {len(history)} 个查询")
    
    def show_statistics(self, args: str = None):
        """显示系统统计信息"""
        stats = self.coordinator.get_system_performance()
        graph_stats = self.coordinator.interest_graph.get_statistics()
        
        print("\n📊 系统统计信息:")
        print("=" * 80)
        
        print("\n🎯 基本统计:")
        print(f"  总查询数: {stats['total_queries']}")
        print(f"  平均满意度: {stats['average_satisfaction']:.2f}")
        print(f"  平均精化次数: {stats['average_refinements']:.2f}")
        
        print("\n📈 兴趣图谱:")
        print(f"  节点数: {graph_stats['total_nodes']}")
        print(f"  边数: {graph_stats['total_edges']}")
        print(f"  图密度: {graph_stats['graph_density']:.3f}")
        print(f"  平均重要性: {graph_stats['avg_importance']:.2f}")
        
        if graph_stats['top_nodes']:
            print("\n  🏆 最重要的兴趣词:")
            for node in graph_stats['top_nodes']:
                print(f"    • {node['name']}: {node['importance']:.2f} (频率: {node['frequency']})")
        
        print("\n" + "=" * 80)
    
    def show_knowledge_graph(self, args: str = None):
        """显示知识图谱可视化"""
        print("\n📚 用户知识图谱")
        print("=" * 80 + "\n")
        
        graph_data = self.coordinator.interest_graph.export()
        nodes = graph_data.get('nodes', {})
        edges = graph_data.get('edges', {})
        query_history = graph_data.get('query_history', [])
        
        if not nodes:
            print("📭 图谱为空。请先进行查询。\n")
            return
        
        # 显示统计信息
        print("📊 图谱统计:")
        print(f"   节点数: {len(nodes)}")
        print(f"   关系数: {len(edges)}")
        print(f"   查询数: {len(query_history)}\n")
        
        # 显示热门话题
        sorted_nodes = sorted(
            nodes.items(),
            key=lambda x: x[1].get('frequency', 0),
            reverse=True
        )
        
        print("🏆 热门话题 (前8):")
        for i, (name, data) in enumerate(sorted_nodes[:8], 1):
            freq = data.get('frequency', 0)
            score = data.get('importance_score', 0)
            bar = "█" * min(int(freq / 2), 20)
            print(f"   {i}. {name:<15} {bar:<20} 频:{freq:3d} 分:{score:.2f}")
        
        # 显示关键关系
        print("\n🔗 关键关系 (按强度):")
        sorted_edges = sorted(
            edges.items(),
            key=lambda x: x[1].get('weight', 0),
            reverse=True
        )
        
        for i, (edge_key, edge_data) in enumerate(sorted_edges[:6], 1):
            weight = edge_data.get('weight', 0)
            if '->' in edge_key:
                source, target = edge_key.split('->')
                print(f"   {i}. {source} → {target} (强度:{weight:.2f})")
        
        # 显示最近查询
        print("\n📋 最近查询 (前5):")
        for i, q in enumerate(query_history[-5:][::-1], 1):
            query = q.get('query', '')[:45]
            satisfaction = q.get('satisfaction', 0)
            stars = "⭐" * int(satisfaction * 5)
            print(f"   {i}. {query:<45} {stars}")
        
        print("\n" + "=" * 80)
        print("\n💡 提示: 使用 'python show_knowledge_graph.py' 查看更详细的可视化\n")
    
    def trigger_evolution(self, args: str = None):
        """触发系统演化"""
        print("\n🔄 触发系统演化...\n")
        
        try:
            report = self.coordinator.evolve()
            
            print("✅ 系统演化完成")
            print("\n演化报告:")
            print(json.dumps(report, indent=2, ensure_ascii=False))
            
        except Exception as e:
            logger.error(f"演化失败: {e}")
            print(f"❌ 演化失败: {e}")
    
    def export_state(self, args: str = None):
        """导出系统状态"""
        try:
            state = self.coordinator.export_state()
            
            filename = f"knowledge_search_state_{self.coordinator.user_id}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(state, f, indent=2, ensure_ascii=False)
            
            print(f"✅ 系统状态已导出到: {filename}")
            
        except Exception as e:
            logger.error(f"导出失败: {e}")
            print(f"❌ 导出失败: {e}")
    
    def import_state(self, filename: str):
        """导入系统状态"""
        if not filename:
            print("❌ 请提供文件名")
            return
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                state = json.load(f)
            
            self.coordinator.import_state(state)
            print(f"✅ 系统状态已从以下文件导入: {filename}")
            
        except Exception as e:
            logger.error(f"导入失败: {e}")
            print(f"❌ 导入失败: {e}")
    
    def clear_history(self, args: str = None):
        """清除查询历史"""
        self.coordinator.conversation_history.clear()
        self.coordinator.turn_counter = 0
        print("✅ 查询历史已清除")
    
    def quit_session(self, args: str = None):
        """退出系统"""
        print("\n👋 感谢使用知识搜索系统！")
        self.session_active = False
    
    def run_interactive(self):
        """运行交互式会话"""
        print("\n" + "=" * 80)
        print("🤖 欢迎使用知识搜索智能体系统")
        print("=" * 80)
        print("这是一个双智能体系统，具有:")
        print("  • 智能体A: 执行搜索和总结")
        print("  • 智能体B: 评估和改进")
        print("  • 动态兴趣图谱: 追踪和增强知识")
        print("\n输入 'help' 查看可用命令")
        print("=" * 80 + "\n")
        
        while self.session_active:
            try:
                # 获取用户输入
                user_input = input("\n> ").strip()
                
                if not user_input:
                    continue
                
                # 解析命令
                parts = user_input.split(None, 1)
                command = parts[0].lower()
                args = parts[1] if len(parts) > 1 else None
                
                # 执行命令
                if command in self.commands:
                    self.commands[command](args)
                else:
                    # 默认作为查询处理
                    self.process_query(user_input)
                
            except KeyboardInterrupt:
                print("\n\n⏹️  被用户中断")
                self.session_active = False
            except Exception as e:
                logger.error(f"错误: {e}")
                print(f"❌ 发生错误: {e}")


def run_demo():
    """运行演示"""
    print("\n" + "=" * 80)
    print("📚 知识搜索智能体系统 - 演示模式")
    print("=" * 80 + "\n")
    
    coordinator = Coordinator("demo_user")
    
    # 演示查询1
    print("🔍 演示查询1: 人工智能是什么？\n")
    result1 = coordinator.process_query("人工智能是什么？", max_search_results=3)
    print(f"✅ 查询完成，评分: {result1['evaluation']['overall_score']:.2f}\n")
    
    # 演示查询2
    print("\n🔍 演示查询2: 深度学习的应用有哪些？\n")
    result2 = coordinator.process_query("深度学习的应用有哪些？", max_search_results=3)
    print(f"✅ 查询完成，评分: {result2['evaluation']['overall_score']:.2f}\n")
    
    # 显示兴趣图谱
    print("\n📊 演示: 用户兴趣图谱")
    print("-" * 80)
    graph_stats = coordinator.interest_graph.get_statistics()
    print(f"节点数: {graph_stats['total_nodes']}")
    print(f"边数: {graph_stats['total_edges']}")
    print(f"顶级兴趣词: {[n['name'] for n in graph_stats['top_nodes']]}\n")
    
    # 演示系统演化
    print("🔄 演示: 系统演化")
    print("-" * 80)
    evolution = coordinator.evolve()
    print(f"演化完成: {json.dumps(evolution, indent=2, ensure_ascii=False)}\n")
    
    # 显示性能统计
    print("\n📈 性能统计:")
    print("-" * 80)
    perf = coordinator.get_system_performance()
    print(f"总查询数: {perf['total_queries']}")
    print(f"平均满意度: {perf['average_satisfaction']:.2f}\n")


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='知识搜索智能体系统',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：
  python main.py                    # 交互式模式
  python main.py --demo             # 演示模式
  python main.py --user alice       # 指定用户ID
        """
    )
    
    parser.add_argument('--demo', action='store_true', help='运行演示模式')
    parser.add_argument('--user', type=str, default='default', help='用户ID')
    parser.add_argument('--query', type=str, help='执行单个查询')
    
    args = parser.parse_args()
    
    if args.demo:
        run_demo()
    else:
        # 交互式模式
        interface = KnowledgeSearchInterface(args.user)
        
        if args.query:
            # 执行单个查询
            interface.process_query(args.query)
        else:
            # 交互式会话
            interface.run_interactive()


if __name__ == '__main__':
    main()
