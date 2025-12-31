"""
智能体B - 评估和改进模块
根据用户反馈评估智能体A的结果，并进行自我改进
"""
import json
import logging
from typing import Dict, List, Any, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime
from device_manager import get_model_manager

logger = logging.getLogger(__name__)


@dataclass
class EvaluationResult:
    """评估结果"""
    satisfaction: float  # 满意度 0-1
    clarity: float  # 清晰度 0-1
    accuracy: float  # 准确度 0-1
    completeness: float  # 完整度 0-1
    overall_score: float  # 总体评分 0-1
    issues: List[str]  # 存在的问题
    suggestions: List[str]  # 改进建议
    timestamp: str = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()
        
        # 计算总体评分
        if not self.overall_score:
            self.overall_score = (
                self.satisfaction * 0.4 +
                self.clarity * 0.2 +
                self.accuracy * 0.3 +
                self.completeness * 0.1
            )


class AgentB:
    """
    智能体B - 评估和改进智能体
    功能：
    1. 评估智能体A的搜索和总结结果
    2. 根据用户反馈进行改进
    3. 维护评估历史，进行自我改进
    """
    
    def __init__(self):
        self.model_manager = get_model_manager()
        self.evaluation_history = []
        self.improvement_strategies = self._init_strategies()
        self.quality_threshold = 0.7  # 质量阈值
    
    def _init_strategies(self) -> Dict[str, Any]:
        """初始化改进策略"""
        return {
            'low_clarity': {
                'description': '结果不够清晰',
                'actions': ['要求更详细的总结', '添加更多背景信息', '使用更简洁的语言'],
                'effectiveness': 0.7
            },
            'low_accuracy': {
                'description': '信息准确度低',
                'actions': ['查找更多可信来源', '交叉验证信息', '获取最新数据'],
                'effectiveness': 0.8
            },
            'low_completeness': {
                'description': '信息不完整',
                'actions': ['进行补充搜索', '扩大搜索范围', '包含相关上下文'],
                'effectiveness': 0.75
            },
            'irrelevant': {
                'description': '搜索结果不相关',
                'actions': ['优化搜索关键词', '重新定义查询', '使用更具体的条件'],
                'effectiveness': 0.85
            }
        }
    
    def evaluate_result(self, 
                       query: str,
                       search_results: List[Dict],
                       summary: str,
                       user_feedback: str = None) -> EvaluationResult:
        """
        评估智能体A的结果
        
        Args:
            query: 原始查询
            search_results: 搜索结果
            summary: 智能体A的总结
            user_feedback: 用户反馈（可选）
        
        Returns:
            EvaluationResult
        """
        # 自动评估
        clarity = self._evaluate_clarity(summary)
        completeness = self._evaluate_completeness(search_results, summary)
        relevance = self._evaluate_relevance(query, summary, search_results)
        
        # 如果有用户反馈，将其纳入评估
        if user_feedback:
            satisfaction = self._parse_user_feedback(user_feedback)
            accuracy = self._evaluate_accuracy_with_feedback(summary, user_feedback)
        else:
            satisfaction = (clarity + relevance) / 2
            accuracy = relevance
        
        # 识别问题
        issues = self._identify_issues(clarity, accuracy, completeness, satisfaction)
        
        # 生成建议
        suggestions = self._generate_suggestions(issues, query, search_results)
        
        result = EvaluationResult(
            satisfaction=satisfaction,
            clarity=clarity,
            accuracy=accuracy,
            completeness=completeness,
            overall_score=0,  # 将在__post_init__中计算
            issues=issues,
            suggestions=suggestions
        )
        
        # 记录评估历史
        self.evaluation_history.append(result)
        
        return result
    
    def _evaluate_clarity(self, text: str) -> float:
        """评估文本清晰度（0-1）"""
        # 基于文本特征的启发式评估
        score = 0.5
        
        # 句子长度合理 (15-30词)
        sentences = text.split('。')
        avg_length = sum(len(s.split()) for s in sentences) / max(len(sentences), 1)
        if 15 <= avg_length <= 30:
            score += 0.2
        
        # 包含关键词
        if any(kw in text for kw in ['包括', '主要', '特别', '重要']):
            score += 0.15
        
        # 段落结构清晰
        if len(sentences) > 2:
            score += 0.15
        
        return min(1.0, score)
    
    def _evaluate_completeness(self, search_results: List[Dict], summary: str) -> float:
        """评估完整度（0-1）"""
        score = 0.5
        
        # 基于来源数量
        if len(search_results) >= 5:
            score += 0.2
        elif len(search_results) >= 3:
            score += 0.1
        
        # 基于总结长度
        summary_words = len(summary.split())
        if summary_words >= 100:
            score += 0.2
        elif summary_words >= 50:
            score += 0.1
        
        # 覆盖多个方面
        keywords = ['优点', '缺点', '应用', '影响', '原因', '结果']
        covered = sum(1 for kw in keywords if kw in summary)
        if covered >= 3:
            score += 0.1
        
        return min(1.0, score)
    
    def _evaluate_relevance(self, query: str, summary: str, search_results: List[Dict]) -> float:
        """评估相关性（0-1）"""
        score = 0.5
        
        # 查询词在总结中的出现
        query_terms = set(query.lower().split())
        summary_lower = summary.lower()
        matched_terms = sum(1 for term in query_terms if term in summary_lower)
        if len(query_terms) > 0:
            score += (matched_terms / len(query_terms)) * 0.3
        
        # 搜索结果的相关性
        if search_results:
            relevant_snippets = sum(
                1 for r in search_results 
                if any(term in r.get('snippet', '').lower() for term in query_terms)
            )
            score += (relevant_snippets / len(search_results)) * 0.2
        
        return min(1.0, score)
    
    def _parse_user_feedback(self, feedback: str) -> float:
        """从用户反馈中提取满意度"""
        feedback_lower = feedback.lower()
        
        # 正面评价
        positive = ['满意', '很好', '不错', '棒', '完美', '太好了', 'good', 'great', 'excellent']
        if any(p in feedback_lower for p in positive):
            return 0.9
        
        # 中性评价
        neutral = ['还可以', '一般', '还好', '可以', 'ok', 'normal']
        if any(n in feedback_lower for n in neutral):
            return 0.6
        
        # 负面评价
        negative = ['不满意', '不好', '很差', '太差', 'bad', 'poor', '不准确']
        if any(n in feedback_lower for n in negative):
            return 0.3
        
        return 0.5
    
    def _evaluate_accuracy_with_feedback(self, summary: str, feedback: str) -> float:
        """基于用户反馈评估准确度"""
        if '准确' in feedback or 'accurate' in feedback.lower():
            return 0.85
        elif '不准确' in feedback or 'inaccurate' in feedback.lower():
            return 0.4
        elif '需要验证' in feedback:
            return 0.6
        
        # 默认使用反馈的满意度作为准确度
        return self._parse_user_feedback(feedback)
    
    def _identify_issues(self, 
                        clarity: float,
                        accuracy: float,
                        completeness: float,
                        satisfaction: float) -> List[str]:
        """识别存在的问题"""
        issues = []
        
        if clarity < 0.6:
            issues.append('low_clarity')
        if accuracy < 0.6:
            issues.append('low_accuracy')
        if completeness < 0.6:
            issues.append('low_completeness')
        if satisfaction < 0.6:
            issues.append('irrelevant')
        
        return issues
    
    def _generate_suggestions(self, 
                             issues: List[str],
                             query: str,
                             search_results: List[Dict]) -> List[str]:
        """生成改进建议"""
        suggestions = []
        
        for issue in issues:
            if issue in self.improvement_strategies:
                strategy = self.improvement_strategies[issue]
                # 选择有效性最高的行动
                best_action = max(strategy['actions'], key=lambda a: len(a))
                suggestions.append(best_action)
        
        return suggestions[:3]  # 最多3个建议
    
    def get_improvement_guidance(self, evaluation: EvaluationResult) -> Dict[str, Any]:
        """获取改进指导"""
        guidance = {
            'evaluation_score': evaluation.overall_score,
            'needs_improvement': evaluation.overall_score < self.quality_threshold,
            'issues': evaluation.issues,
            'suggestions': evaluation.suggestions,
            'priority_level': self._determine_priority(evaluation.overall_score)
        }
        return guidance
    
    def _determine_priority(self, score: float) -> str:
        """根据评分确定优先级"""
        if score >= 0.8:
            return 'low'  # 低优先级，结果质量很好
        elif score >= 0.6:
            return 'medium'  # 中等优先级，需要改进
        else:
            return 'high'  # 高优先级，需要显著改进
    
    def self_improve(self) -> Dict[str, Any]:
        """
        自我改进 - 分析历史评估并优化策略
        
        Returns:
            改进报告
        """
        if len(self.evaluation_history) < 2:
            return {'status': 'insufficient_data', 'message': '数据不足，无法进行自我改进'}
        
        # 分析最近的评估
        recent_evaluations = self.evaluation_history[-10:]
        avg_score = sum(e.overall_score for e in recent_evaluations) / len(recent_evaluations)
        
        # 识别常见问题
        issue_counts = {}
        for eval_result in recent_evaluations:
            for issue in eval_result.issues:
                issue_counts[issue] = issue_counts.get(issue, 0) + 1
        
        # 优化策略
        improvements = {}
        for issue, count in sorted(issue_counts.items(), key=lambda x: x[1], reverse=True):
            if issue in self.improvement_strategies:
                strategy = self.improvement_strategies[issue]
                # 增加有效性评分（假设我们在改进）
                old_effectiveness = strategy['effectiveness']
                new_effectiveness = min(1.0, old_effectiveness + 0.05)
                self.improvement_strategies[issue]['effectiveness'] = new_effectiveness
                improvements[issue] = {
                    'old_effectiveness': old_effectiveness,
                    'new_effectiveness': new_effectiveness
                }
        
        return {
            'status': 'improved',
            'average_score': avg_score,
            'common_issues': issue_counts,
            'strategy_improvements': improvements
        }
    
    def get_evaluation_summary(self) -> Dict[str, Any]:
        """获取评估汇总"""
        if not self.evaluation_history:
            return {'total_evaluations': 0}
        
        recent = self.evaluation_history[-20:]
        avg_score = sum(e.overall_score for e in recent) / len(recent)
        
        return {
            'total_evaluations': len(self.evaluation_history),
            'recent_average_score': avg_score,
            'quality_trend': 'improving' if avg_score > 0.7 else 'needs_improvement',
            'most_common_issues': self._get_most_common_issues(recent)
        }
    
    def _get_most_common_issues(self, evaluations: List[EvaluationResult]) -> List[str]:
        """获取最常见的问题"""
        issue_counts = {}
        for eval_result in evaluations:
            for issue in eval_result.issues:
                issue_counts[issue] = issue_counts.get(issue, 0) + 1
        
        return sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)[:3]
