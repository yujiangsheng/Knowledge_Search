"""
知识搜索双智能体系统
一个集成了搜索、评估、改进和演化能力的AI系统
"""

__version__ = '1.0.0'
__author__ = 'AI Assistant'

from device_manager import DeviceManager, ModelManager, get_device_manager, get_model_manager
from search_engine import SearchEngine, get_search_engine
from agent_a import AgentA, SearchAndSummaryResult
from agent_b import AgentB, EvaluationResult
from interest_graph import InterestGraph, InterestNode, InterestEdge
from coordinator import Coordinator, ConversationTurn
from config import get_config, update_config

__all__ = [
    'DeviceManager',
    'ModelManager',
    'get_device_manager',
    'get_model_manager',
    'SearchEngine',
    'get_search_engine',
    'AgentA',
    'SearchAndSummaryResult',
    'AgentB',
    'EvaluationResult',
    'InterestGraph',
    'InterestNode',
    'InterestEdge',
    'Coordinator',
    'ConversationTurn',
    'get_config',
    'update_config',
]
