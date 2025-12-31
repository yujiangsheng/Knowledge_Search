"""
协调器 - 管理智能体A和B的交互和演化
"""
import json
import logging
from typing import Dict, List, Any, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
from agent_a import AgentA, SearchAndSummaryResult
from agent_b import AgentB, EvaluationResult
from interest_graph import InterestGraph

logger = logging.getLogger(__name__)


@dataclass
class ConversationTurn:
    """对话轮次"""
    turn_id: int
    user_query: str
    agent_a_result: SearchAndSummaryResult = None
    agent_b_evaluation: EvaluationResult = None
    user_feedback: str = None
    refined_result: SearchAndSummaryResult = None
    timestamp: str = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()


class Coordinator:
    """
    协调器 - 管理双智能体系统
    
    功能：
    1. 协调智能体A和B的交互
    2. 处理反馈循环
    3. 管理兴趣图谱演化
    4. 追踪系统性能
    """
    
    def __init__(self, user_id: str = "default"):
        self.user_id = user_id
        self.agent_a = AgentA(use_interest_graph=True)
        self.agent_b = AgentB()
        self.interest_graph = InterestGraph(user_id)
        
        # 连接agents和interest_graph
        self.agent_a.set_interest_graph(self.interest_graph)
        
        # 对话历史
        self.conversation_history: List[ConversationTurn] = []
        self.turn_counter = 0
        
        # 性能追踪
        self.performance_metrics = {
            'total_queries': 0,
            'average_satisfaction': 0.0,
            'average_refinements': 0.0,
            'quality_trend': []
        }
    
    def process_query(self, user_query: str, 
                     max_search_results: int = 5,
                     allow_refinement: bool = True) -> Dict[str, Any]:
        """
        处理用户查询
        
        流程：
        1. 智能体A执行搜索和总结
        2. 智能体B评估结果
        3. 如果质量不满足，可以进行精化
        4. 更新兴趣图谱
        
        Args:
            user_query: 用户查询
            max_search_results: 最大搜索结果数
            allow_refinement: 是否允许精化
        
        Returns:
            完整的处理结果
        """
        self.turn_counter += 1
        logger.info(f"=== 处理查询轮次 {self.turn_counter} ===")
        logger.info(f"用户查询: {user_query}")
        
        # 创建对话轮次
        turn = ConversationTurn(
            turn_id=self.turn_counter,
            user_query=user_query
        )
        
        # 步骤1: 智能体A搜索和总结
        logger.info("步骤1: 智能体A执行搜索...")
        agent_a_result = self.agent_a.search_and_summarize(
            user_query,
            max_results=max_search_results,
            use_interest_terms=True
        )
        turn.agent_a_result = agent_a_result
        
        # 步骤2: 智能体B评估
        logger.info("步骤2: 智能体B评估结果...")
        evaluation = self.agent_b.evaluate_result(
            query=user_query,
            search_results=[
                {'title': r.title, 'snippet': r.snippet, 'url': r.url}
                for r in agent_a_result.search_results
            ],
            summary=agent_a_result.summary
        )
        turn.agent_b_evaluation = evaluation
        
        # 获取改进指导
        guidance = self.agent_b.get_improvement_guidance(evaluation)
        logger.info(f"评分: {evaluation.overall_score:.2f}, 优先级: {guidance['priority_level']}")
        
        # 步骤3: 如果需要，进行精化
        refined_result = None
        refinement_count = 0
        
        if guidance['needs_improvement'] and allow_refinement:
            logger.info("步骤3: 执行结果精化...")
            refined_result = self._refine_result(
                user_query,
                evaluation,
                agent_a_result,
                max_search_results
            )
            turn.refined_result = refined_result
            refinement_count = 1
        
        # 步骤4: 更新兴趣图谱
        logger.info("步骤4: 更新兴趣图谱...")
        self._update_interest_graph(
            user_query,
            agent_a_result,
            evaluation
        )
        
        # 步骤5: 更新性能指标
        self._update_performance_metrics(evaluation, refinement_count)
        
        # 保存对话轮次
        self.conversation_history.append(turn)
        
        # 返回结果
        final_result = refined_result if refined_result else agent_a_result
        
        return {
            'turn_id': self.turn_counter,
            'user_query': user_query,
            'search_results': [
                {
                    'title': r.title,
                    'url': r.url,
                    'snippet': r.snippet,
                    'source': r.source
                }
                for r in final_result.search_results
            ],
            'summary': final_result.summary,
            'confidence': final_result.confidence,
            'evaluation': {
                'overall_score': evaluation.overall_score,
                'satisfaction': evaluation.satisfaction,
                'clarity': evaluation.clarity,
                'accuracy': evaluation.accuracy,
                'completeness': evaluation.completeness,
                'issues': evaluation.issues,
                'suggestions': evaluation.suggestions
            },
            'was_refined': refined_result is not None,
            'refinement_count': refinement_count,
            'guidance': guidance
        }
    
    def _refine_result(self,
                      original_query: str,
                      evaluation: EvaluationResult,
                      original_result: SearchAndSummaryResult,
                      max_search_results: int) -> SearchAndSummaryResult:
        """
        精化搜索结果
        
        Args:
            original_query: 原始查询
            evaluation: 评估结果
            original_result: 原始搜索结果
            max_search_results: 最大结果数
        
        Returns:
            精化后的搜索结果
        """
        # 选择改进方向
        feedback_for_refinement = self._select_refinement_strategy(evaluation)
        
        logger.info(f"精化策略: {feedback_for_refinement}")
        
        # 执行精化搜索
        refined_result = self.agent_a.refine_search(
            original_query,
            feedback_for_refinement,
            max_search_results
        )
        
        # 重新评估
        re_evaluation = self.agent_b.evaluate_result(
            query=original_query,
            search_results=[
                {'title': r.title, 'snippet': r.snippet, 'url': r.url}
                for r in refined_result.search_results
            ],
            summary=refined_result.summary
        )
        
        logger.info(f"精化后评分: {re_evaluation.overall_score:.2f}")
        
        # 如果精化改进了结果，返回精化版本
        if re_evaluation.overall_score > evaluation.overall_score:
            return refined_result
        else:
            # 否则返回原始结果
            return original_result
    
    def _select_refinement_strategy(self, evaluation: EvaluationResult) -> str:
        """选择精化策略"""
        issues = evaluation.issues
        
        if not issues:
            return "扩展搜索"
        
        issue = issues[0]  # 选择第一个问题
        
        strategies = {
            'low_clarity': "请提供更清晰和结构化的答案",
            'low_accuracy': "请查找更可靠和权威的来源",
            'low_completeness': "请提供更完整和详细的答案",
            'irrelevant': "请重新理解查询并进行相关搜索"
        }
        
        return strategies.get(issue, "扩展搜索")
    
    def _update_interest_graph(self,
                               query: str,
                               result: SearchAndSummaryResult,
                               evaluation: EvaluationResult):
        """更新兴趣图谱"""
        self.interest_graph.add_query(
            query=query,
            search_results_count=len(result.search_results),
            user_satisfaction=evaluation.overall_score,
            search_duration=0.0  # TODO: 实际计时
        )
    
    def _update_performance_metrics(self,
                                   evaluation: EvaluationResult,
                                   refinement_count: int):
        """更新性能指标"""
        self.performance_metrics['total_queries'] += 1
        
        # 更新平均满意度
        current_avg = self.performance_metrics['average_satisfaction']
        new_avg = (
            current_avg * (self.performance_metrics['total_queries'] - 1) +
            evaluation.overall_score
        ) / self.performance_metrics['total_queries']
        self.performance_metrics['average_satisfaction'] = new_avg
        
        # 更新平均精化次数
        current_refinement_avg = self.performance_metrics['average_refinements']
        new_refinement_avg = (
            current_refinement_avg * (self.performance_metrics['total_queries'] - 1) +
            refinement_count
        ) / self.performance_metrics['total_queries']
        self.performance_metrics['average_refinements'] = new_refinement_avg
        
        # 追踪质量趋势
        self.performance_metrics['quality_trend'].append(evaluation.overall_score)
        if len(self.performance_metrics['quality_trend']) > 50:
            self.performance_metrics['quality_trend'].pop(0)
    
    def process_user_feedback(self, user_feedback: str) -> Dict[str, Any]:
        """
        处理用户反馈
        
        Args:
            user_feedback: 用户反馈
        
        Returns:
            反馈处理结果
        """
        if not self.conversation_history:
            return {'status': 'error', 'message': '没有前一个查询需要反馈'}
        
        last_turn = self.conversation_history[-1]
        logger.info(f"处理反馈: {user_feedback}")
        
        # 记录反馈
        last_turn.user_feedback = user_feedback
        
        # 智能体B进行自我改进
        improvement_report = self.agent_b.self_improve()
        
        # 更新兴趣图谱的反馈
        self.interest_graph.record_user_feedback(
            last_turn.user_query,
            user_feedback,
            self.agent_b._parse_user_feedback(user_feedback)
        )
        
        return {
            'status': 'processed',
            'improvement_report': improvement_report,
            'new_evaluation_summary': self.agent_b.get_evaluation_summary()
        }
    
    def evolve(self) -> Dict[str, Any]:
        """
        执行系统演化
        
        包括：
        1. 兴趣图谱演化
        2. 智能体B的自我改进
        3. 系统级别的优化
        
        Returns:
            演化报告
        """
        logger.info("=== 系统演化 ===")
        
        # 1. 图演化
        self.interest_graph.evolve()
        graph_stats = self.interest_graph.get_statistics()
        
        # 2. 智能体B自我改进
        agent_b_improvement = self.agent_b.self_improve()
        
        # 3. 生成演化报告
        evolution_report = {
            'timestamp': datetime.now().isoformat(),
            'graph_evolution': {
                'nodes_count': graph_stats['total_nodes'],
                'edges_count': graph_stats['total_edges'],
                'top_interests': graph_stats['top_nodes']
            },
            'agent_b_improvement': agent_b_improvement,
            'system_performance': self.get_system_performance()
        }
        
        return evolution_report
    
    def get_system_performance(self) -> Dict[str, Any]:
        """获取系统性能报告"""
        return {
            'total_queries': self.performance_metrics['total_queries'],
            'average_satisfaction': self.performance_metrics['average_satisfaction'],
            'average_refinements': self.performance_metrics['average_refinements'],
            'quality_trend': self.performance_metrics['quality_trend'][-10:],  # 最后10个
            'evaluation_summary': self.agent_b.get_evaluation_summary(),
            'graph_statistics': self.interest_graph.get_statistics()
        }
    
    def export_state(self) -> Dict[str, Any]:
        """导出系统状态"""
        return {
            'user_id': self.user_id,
            'turn_counter': self.turn_counter,
            'conversation_count': len(self.conversation_history),
            'performance_metrics': self.performance_metrics,
            'interest_graph': self.interest_graph.export(),
            'agent_b_evaluation_summary': self.agent_b.get_evaluation_summary()
        }
    
    def import_state(self, state: Dict[str, Any]):
        """导入系统状态"""
        self.user_id = state.get('user_id', 'default')
        self.turn_counter = state.get('turn_counter', 0)
        self.performance_metrics = state.get('performance_metrics', {})
        self.interest_graph.import_data(state.get('interest_graph', {}))
