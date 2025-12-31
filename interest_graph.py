"""
用户兴趣图谱系统
动态构建和演化用户的知识兴趣图，增强搜索能力
"""
import json
import logging
from typing import Dict, List, Set, Tuple, Any
from dataclasses import dataclass, field, asdict
from datetime import datetime
import networkx as nx
from collections import defaultdict, Counter

logger = logging.getLogger(__name__)


@dataclass
class InterestNode:
    """兴趣节点"""
    name: str
    frequency: int = 1  # 访问频率
    depth: int = 0  # 在图中的深度
    related_queries: List[str] = field(default_factory=list)
    last_accessed: str = None
    importance_score: float = 0.5
    
    def __post_init__(self):
        if self.last_accessed is None:
            self.last_accessed = datetime.now().isoformat()


@dataclass
class InterestEdge:
    """兴趣关系边"""
    source: str
    target: str
    weight: float = 1.0  # 关系强度
    interaction_count: int = 1  # 相互作用次数
    last_interaction: str = None
    
    def __post_init__(self):
        if self.last_interaction is None:
            self.last_interaction = datetime.now().isoformat()


class InterestGraph:
    """
    用户兴趣图谱
    
    功能：
    1. 动态构建用户兴趣知识图
    2. 根据用户行为演化
    3. 为搜索提供上下文
    4. 预测用户可能的下一个查询
    """
    
    def __init__(self, user_id: str = "default"):
        self.user_id = user_id
        self.graph = nx.DiGraph()  # 有向图
        self.nodes: Dict[str, InterestNode] = {}
        self.edges: Dict[Tuple[str, str], InterestEdge] = {}
        self.query_history = []
        self.click_history = []
        self.config = {
            'decay_factor': 0.95,  # 旧节点衰减因子
            'max_nodes': 1000,  # 最大节点数
            'similarity_threshold': 0.3,  # 相似度阈值
        }
    
    def add_query(self, query: str, search_results_count: int = 0, 
                 user_satisfaction: float = 0.5, search_duration: float = 0.0):
        """
        添加新查询到兴趣图
        
        Args:
            query: 查询文本
            search_results_count: 搜索结果数
            user_satisfaction: 用户满意度
            search_duration: 搜索耗时
        """
        # 记录查询历史
        self.query_history.append({
            'query': query,
            'timestamp': datetime.now().isoformat(),
            'results_count': search_results_count,
            'satisfaction': user_satisfaction,
            'duration': search_duration
        })
        
        # 提取关键词
        keywords = self._extract_keywords(query)
        
        # 更新或创建节点
        for keyword in keywords:
            self._add_or_update_node(keyword, query, user_satisfaction)
        
        # 更新节点之间的关系
        if len(keywords) > 1:
            self._update_node_relationships(keywords)
        
        # 清理图（防止无限增长）
        if len(self.nodes) > self.config['max_nodes']:
            self._cleanup_graph()
    
    def _extract_keywords(self, query: str) -> List[str]:
        """
        从查询中提取关键词
        
        Args:
            query: 查询文本
        
        Returns:
            关键词列表
        """
        # 简单的关键词提取（去除停用词）
        stop_words = {'的', '是', '和', '了', '在', '有', '中', '一', '个', '上', '不', '为', '以'}
        words = query.split()
        
        # 过滤停用词和短词
        keywords = [w for w in words if w not in stop_words and len(w) >= 2]
        
        return keywords if keywords else [query]
    
    def _add_or_update_node(self, keyword: str, query: str, satisfaction: float):
        """
        添加或更新节点
        
        Args:
            keyword: 关键词
            query: 来源查询
            satisfaction: 满意度
        """
        if keyword not in self.nodes:
            # 创建新节点
            node = InterestNode(
                name=keyword,
                frequency=1,
                importance_score=satisfaction
            )
            self.nodes[keyword] = node
            self.graph.add_node(keyword)
        else:
            # 更新现有节点
            node = self.nodes[keyword]
            node.frequency += 1
            node.last_accessed = datetime.now().isoformat()
            # 更新重要性评分（加权移动平均）
            node.importance_score = (
                node.importance_score * 0.7 + satisfaction * 0.3
            )
        
        # 添加相关查询
        if query not in self.nodes[keyword].related_queries:
            self.nodes[keyword].related_queries.append(query)
    
    def _update_node_relationships(self, keywords: List[str]):
        """
        更新节点之间的关系
        
        Args:
            keywords: 关键词列表
        """
        # 为每对关键词创建或更新边
        for i, source in enumerate(keywords):
            for target in keywords[i+1:]:
                edge_key = (source, target)
                
                if edge_key not in self.edges:
                    # 创建新边
                    edge = InterestEdge(source, target, weight=1.0)
                    self.edges[edge_key] = edge
                    self.graph.add_edge(source, target, weight=1.0)
                else:
                    # 更新现有边
                    edge = self.edges[edge_key]
                    edge.weight += 0.5
                    edge.interaction_count += 1
                    edge.last_interaction = datetime.now().isoformat()
                    self.graph[source][target]['weight'] = edge.weight
    
    def get_related_terms(self, query: str, top_k: int = 5) -> List[str]:
        """
        获取相关的术语
        
        Args:
            query: 查询
            top_k: 返回的最多术语数
        
        Returns:
            相关术语列表
        """
        keywords = self._extract_keywords(query)
        
        related = set()
        for keyword in keywords:
            if keyword in self.graph:
                # 获取直接邻居
                neighbors = list(self.graph.successors(keyword))
                related.update(neighbors)
                
                # 获取入边节点
                predecessors = list(self.graph.predecessors(keyword))
                related.update(predecessors)
        
        # 按重要性排序
        if related:
            related_list = list(related)
            related_list.sort(
                key=lambda x: self.nodes[x].importance_score if x in self.nodes else 0,
                reverse=True
            )
            return related_list[:top_k]
        
        return []
    
    def get_context_for_query(self, query: str) -> Dict[str, Any]:
        """
        获取查询的上下文信息
        
        Args:
            query: 查询
        
        Returns:
            上下文信息字典
        """
        keywords = self._extract_keywords(query)
        related_terms = self.get_related_terms(query)
        
        # 计算查询在图中的"距离"
        query_distance = self._calculate_query_distance(keywords)
        
        return {
            'keywords': keywords,
            'related_terms': related_terms,
            'distance_from_root': query_distance,
            'suggested_refinements': self._suggest_refinements(keywords),
            'similar_past_queries': self._find_similar_queries(query)
        }
    
    def _calculate_query_distance(self, keywords: List[str]) -> float:
        """计算查询距离（新颖性指标）"""
        if not keywords:
            return 1.0
        
        # 计算平均节点频率
        frequencies = [
            self.nodes[kw].frequency if kw in self.nodes else 0
            for kw in keywords
        ]
        
        avg_frequency = sum(frequencies) / len(frequencies) if frequencies else 0
        
        # 高频=已知，低频=新颖
        return 1.0 / (1.0 + avg_frequency)
    
    def _suggest_refinements(self, keywords: List[str]) -> List[str]:
        """建议查询优化"""
        suggestions = []
        
        for keyword in keywords:
            if keyword in self.nodes:
                node = self.nodes[keyword]
                # 推荐相关查询
                if node.related_queries:
                    suggestions.extend(node.related_queries[-3:])
        
        return list(set(suggestions))[:5]
    
    def _find_similar_queries(self, query: str, max_results: int = 3) -> List[Dict]:
        """找到相似的历史查询"""
        similar = []
        query_words = set(self._extract_keywords(query))
        
        for hist in self.query_history[-50:]:  # 只查看最近50个
            hist_words = set(self._extract_keywords(hist['query']))
            
            # 计算Jaccard相似度
            if hist_words and query_words:
                intersection = len(query_words & hist_words)
                union = len(query_words | hist_words)
                similarity = intersection / union
                
                if similarity > self.config['similarity_threshold']:
                    similar.append({
                        'query': hist['query'],
                        'similarity': similarity,
                        'satisfaction': hist['satisfaction'],
                        'timestamp': hist['timestamp']
                    })
        
        # 按相似度排序
        similar.sort(key=lambda x: x['similarity'], reverse=True)
        return similar[:max_results]
    
    def record_user_feedback(self, query: str, feedback: str, 
                            satisfaction: float = 0.5):
        """
        记录用户反馈
        
        Args:
            query: 查询
            feedback: 反馈文本
            satisfaction: 满意度
        """
        keywords = self._extract_keywords(query)
        
        for keyword in keywords:
            if keyword in self.nodes:
                # 根据反馈更新重要性
                if '满意' in feedback or 'good' in feedback.lower():
                    self.nodes[keyword].importance_score = min(
                        1.0, 
                        self.nodes[keyword].importance_score + 0.1
                    )
                elif '不满意' in feedback or 'bad' in feedback.lower():
                    self.nodes[keyword].importance_score = max(
                        0.0,
                        self.nodes[keyword].importance_score - 0.1
                    )
    
    def evolve(self):
        """
        图的演化过程
        1. 衰减旧节点的权重
        2. 发现新的聚类
        3. 剪枝低质量节点
        """
        current_time = datetime.now()
        
        # 衰减旧节点
        for keyword, node in list(self.nodes.items()):
            last_accessed = datetime.fromisoformat(node.last_accessed)
            days_ago = (current_time - last_accessed).days
            
            # 指数衰减
            decay = self.config['decay_factor'] ** (days_ago / 30)
            node.importance_score *= decay
        
        # 剪枝低质量或不活跃的节点
        nodes_to_remove = []
        for keyword, node in self.nodes.items():
            if node.importance_score < 0.1 and node.frequency < 2:
                nodes_to_remove.append(keyword)
        
        for keyword in nodes_to_remove:
            self._remove_node(keyword)
        
        logger.info(f"图演化: 移除 {len(nodes_to_remove)} 个低质量节点")
    
    def _remove_node(self, keyword: str):
        """移除节点"""
        if keyword in self.nodes:
            del self.nodes[keyword]
        if keyword in self.graph:
            self.graph.remove_node(keyword)
        
        # 移除相关边
        edges_to_remove = [
            e for e in self.edges.keys() 
            if e[0] == keyword or e[1] == keyword
        ]
        for edge in edges_to_remove:
            del self.edges[edge]
    
    def _cleanup_graph(self):
        """清理图，移除低质量节点"""
        logger.info(f"图清理: 节点数 {len(self.nodes)}")
        
        # 移除重要性最低的节点
        sorted_nodes = sorted(
            self.nodes.items(),
            key=lambda x: x[1].importance_score
        )
        
        nodes_to_remove_count = len(self.nodes) - self.config['max_nodes']
        for i in range(nodes_to_remove_count):
            self._remove_node(sorted_nodes[i][0])
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取图的统计信息"""
        if not self.nodes:
            return {
                'total_nodes': 0,
                'total_edges': 0,
                'avg_importance': 0,
                'total_queries': 0
            }
        
        importance_scores = [n.importance_score for n in self.nodes.values()]
        
        return {
            'total_nodes': len(self.nodes),
            'total_edges': len(self.edges),
            'total_queries': len(self.query_history),
            'avg_importance': sum(importance_scores) / len(importance_scores),
            'max_importance': max(importance_scores),
            'min_importance': min(importance_scores),
            'graph_density': nx.density(self.graph),
            'top_nodes': self._get_top_nodes(5)
        }
    
    def _get_top_nodes(self, k: int = 5) -> List[Dict[str, Any]]:
        """获取最重要的节点"""
        sorted_nodes = sorted(
            self.nodes.items(),
            key=lambda x: (x[1].importance_score, x[1].frequency),
            reverse=True
        )
        
        return [
            {
                'name': name,
                'importance': node.importance_score,
                'frequency': node.frequency
            }
            for name, node in sorted_nodes[:k]
        ]
    
    def export(self) -> Dict[str, Any]:
        """导出图的数据"""
        return {
            'user_id': self.user_id,
            'nodes': {name: asdict(node) for name, node in self.nodes.items()},
            'edges': {str(k): asdict(v) for k, v in self.edges.items()},
            'query_history': self.query_history[-100:],  # 最后100个查询
            'statistics': self.get_statistics()
        }
    
    def import_data(self, data: Dict[str, Any]):
        """导入图的数据"""
        self.user_id = data.get('user_id', 'default')
        
        # 导入节点
        for name, node_data in data.get('nodes', {}).items():
            node = InterestNode(**node_data)
            self.nodes[name] = node
            self.graph.add_node(name)
        
        # 导入边
        for edge_key, edge_data in data.get('edges', {}).items():
            edge = InterestEdge(**edge_data)
            self.edges[eval(edge_key)] = edge
            self.graph.add_edge(
                edge.source, 
                edge.target, 
                weight=edge.weight
            )
        
        # 导入查询历史
        self.query_history = data.get('query_history', [])
