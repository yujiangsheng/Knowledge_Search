"""
智能体A - 搜索和总结模块
集成搜索API、调用LLM进行总结
"""
import logging
from typing import Dict, List, Any, Tuple
from dataclasses import dataclass
from datetime import datetime
from search_engine import get_search_engine
from device_manager import get_model_manager

logger = logging.getLogger(__name__)


@dataclass
class SearchResult:
    """搜索结果数据类"""
    title: str
    url: str
    snippet: str
    source: str
    content: str = ""


@dataclass
class SearchAndSummaryResult:
    """搜索和总结结果"""
    query: str
    search_results: List[SearchResult]
    summary: str
    confidence: float
    timestamp: str = None
    search_depth: int = 1  # 搜索深度，用于追踪多轮搜索
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()


class AgentA:
    """
    智能体A - 搜索和总结智能体
    功能：
    1. 执行真实搜索
    2. 总结搜索结果
    3. 处理搜索结果
    """
    
    def __init__(self, use_interest_graph=True):
        self.search_engine = get_search_engine()
        self.model_manager = get_model_manager()
        self.use_interest_graph = use_interest_graph
        self.interest_graph = None  # 将在coordinator中设置
        self.search_history = []
    
    def set_interest_graph(self, graph):
        """设置兴趣图谱"""
        self.interest_graph = graph
    
    def search_and_summarize(self, 
                            query: str,
                            max_results: int = 5,
                            use_interest_terms: bool = True) -> SearchAndSummaryResult:
        """
        执行搜索和总结
        
        Args:
            query: 用户查询
            max_results: 最大搜索结果数
            use_interest_terms: 是否使用兴趣图谱优化查询
        
        Returns:
            SearchAndSummaryResult
        """
        # 优化查询（使用兴趣图谱）
        optimized_query = self._optimize_query(query) if use_interest_terms else query
        
        # 执行搜索
        search_results = self._search(optimized_query, max_results)
        
        if not search_results:
            return SearchAndSummaryResult(
                query=query,
                search_results=[],
                summary="未找到相关搜索结果",
                confidence=0.0,
                search_depth=1
            )
        
        # 总结结果
        summary = self._summarize_results(search_results, query)
        
        # 计算置信度
        confidence = self._calculate_confidence(search_results, summary, query)
        
        result = SearchAndSummaryResult(
            query=query,
            search_results=search_results,
            summary=summary,
            confidence=confidence,
            search_depth=1
        )
        
        # 记录搜索历史
        self.search_history.append(result)
        
        return result
    
    def _optimize_query(self, query: str) -> str:
        """
        使用兴趣图谱优化查询
        
        Args:
            query: 原始查询
        
        Returns:
            优化后的查询
        """
        if not self.interest_graph:
            return query
        
        # 获取相关的兴趣词
        related_terms = self.interest_graph.get_related_terms(query)
        
        if related_terms:
            # 添加相关词来扩展查询
            expanded_query = query + " " + " ".join(related_terms[:2])
            logger.info(f"查询优化: {query} -> {expanded_query}")
            return expanded_query
        
        return query
    
    def _search(self, query: str, max_results: int = 5) -> List[SearchResult]:
        """
        执行搜索
        
        Args:
            query: 搜索查询
            max_results: 最大结果数
        
        Returns:
            搜索结果列表
        """
        try:
            raw_results = self.search_engine.search(query, max_results)
            
            results = []
            for raw in raw_results:
                # 获取页面内容（可选，用于更详细的总结）
                content = self.search_engine.get_page_content(raw['url'])
                
                result = SearchResult(
                    title=raw['title'],
                    url=raw['url'],
                    snippet=raw['snippet'],
                    source=raw['source'],
                    content=content
                )
                results.append(result)
            
            logger.info(f"搜索完成: 获得 {len(results)} 个结果")
            return results
        
        except Exception as e:
            logger.error(f"搜索失败: {e}")
            return []
    
    def _summarize_results(self, search_results: List[SearchResult], query: str) -> str:
        """
        总结搜索结果
        
        Args:
            search_results: 搜索结果列表
            query: 原始查询
        
        Returns:
            总结文本
        """
        try:
            # 组合所有搜索结果
            combined_text = self._combine_search_results(search_results)
            
            # 构造总结提示
            prompt = f"""基于以下搜索结果，请用中文回答用户的问题。
            
用户问题: {query}

搜索结果:
{combined_text}

请根据上述搜索结果提供一个清晰、准确、完整的答案。答案应该：
1. 直接回答用户的问题
2. 包含关键信息和重要细节
3. 如果有多个方面，按逻辑组织
4. 避免无关信息

答案:"""
            
            # 使用LLM生成总结
            summary = self.model_manager.generate(
                prompt,
                max_length=500,
                temperature=0.5
            )
            
            return summary.strip()
        
        except Exception as e:
            logger.error(f"总结失败: {e}")
            # 返回合并的片段作为备选
            return self._combine_search_results(search_results)
    
    def _combine_search_results(self, search_results: List[SearchResult]) -> str:
        """
        合并搜索结果为文本
        
        Args:
            search_results: 搜索结果列表
        
        Returns:
            合并后的文本
        """
        combined = []
        for i, result in enumerate(search_results, 1):
            combined.append(f"[来源 {i}] 标题: {result.title}")
            combined.append(f"摘要: {result.snippet}")
            if result.content:
                combined.append(f"内容: {result.content[:500]}")  # 限制长度
            combined.append("")
        
        return "\n".join(combined)
    
    def _calculate_confidence(self, 
                             search_results: List[SearchResult],
                             summary: str,
                             query: str) -> float:
        """
        计算结果置信度
        
        Args:
            search_results: 搜索结果
            summary: 总结
            query: 查询
        
        Returns:
            置信度 (0-1)
        """
        confidence = 0.5
        
        # 基于搜索结果数量
        if len(search_results) >= 5:
            confidence += 0.2
        elif len(search_results) >= 3:
            confidence += 0.1
        
        # 基于查询词在总结中的覆盖
        query_terms = set(query.lower().split())
        summary_lower = summary.lower()
        coverage = sum(1 for term in query_terms if term in summary_lower) / max(len(query_terms), 1)
        confidence += coverage * 0.2
        
        # 基于总结长度（过短或过长都降低置信度）
        summary_words = len(summary.split())
        if 50 <= summary_words <= 300:
            confidence += 0.1
        
        return min(1.0, confidence)
    
    def refine_search(self, 
                     original_query: str,
                     feedback: str,
                     max_results: int = 5) -> SearchAndSummaryResult:
        """
        根据反馈精化搜索
        
        Args:
            original_query: 原始查询
            feedback: 用户或智能体B的反馈
            max_results: 最大结果数
        
        Returns:
            精化后的搜索结果
        """
        # 基于反馈优化查询
        refined_query = self._refine_query_from_feedback(original_query, feedback)
        
        logger.info(f"精化查询: {original_query} -> {refined_query}")
        
        # 执行新的搜索
        return self.search_and_summarize(refined_query, max_results, use_interest_terms=True)
    
    def _refine_query_from_feedback(self, query: str, feedback: str) -> str:
        """
        基于反馈精化查询
        
        Args:
            query: 原始查询
            feedback: 反馈
        
        Returns:
            精化后的查询
        """
        # 简单的反馈处理规则
        if '更详细' in feedback or 'more details' in feedback.lower():
            return f"{query} 详细解释"
        elif '更新' in feedback or 'latest' in feedback.lower():
            return f"{query} 最新"
        elif '对比' in feedback or 'comparison' in feedback.lower():
            return f"{query} 对比 差异"
        elif '原因' in feedback or 'why' in feedback.lower():
            return f"{query} 原因 解释"
        else:
            # 默认添加更多背景
            return f"{query} 背景 相关信息"
    
    def get_search_history(self) -> List[SearchAndSummaryResult]:
        """获取搜索历史"""
        return self.search_history
