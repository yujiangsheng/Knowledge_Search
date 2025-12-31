"""
配置文件 - 系统参数配置
"""

import os
from typing import Dict, Any

# 设备配置
DEVICE_CONFIG = {
    'priority': ['cuda', 'mps', 'cpu'],  # 设备优先级：GPU > MPS > CPU
    'device_timeout': 5,  # 设备检测超时
}

# 模型配置
MODEL_CONFIG = {
    'model_name': 'Qwen/Qwen2.5-0.5B-Instruct',  # Hugging Face模型
    'cache_dir': os.path.expanduser('~/.cache/huggingface'),
    'torch_dtype': 'float32',  # 数据类型
}

# 搜索配置
SEARCH_CONFIG = {
    'engine': 'duckduckgo',  # 搜索引擎
    'max_results': 5,  # 默认最大结果数
    'timeout': 10,  # 请求超时
    'cache_size': 100,  # 搜索缓存大小
    'rate_limit': 1,  # 最小请求间隔（秒）
}

# 文本生成配置
GENERATION_CONFIG = {
    'max_length': 1024,  # 最大生成长度（增加到1024以处理较长输入）
    'min_length': 50,  # 最小生成长度
    'temperature': 0.7,  # 温度参数
    'top_p': 0.9,  # top-p采样
    'do_sample': True,  # 使用采样
}

# 总结配置
SUMMARIZATION_CONFIG = {
    'max_length': 512,  # 最大摘要长度（增加到512）
    'min_length': 50,  # 最小摘要长度
    'temperature': 0.5,  # 总结温度（更低=更确定）
}

# 智能体B评估配置
EVALUATION_CONFIG = {
    'quality_threshold': 0.7,  # 质量阈值
    'satisfaction_weight': 0.4,  # 满意度权重
    'clarity_weight': 0.2,  # 清晰度权重
    'accuracy_weight': 0.3,  # 准确度权重
    'completeness_weight': 0.1,  # 完整度权重
}

# 兴趣图谱配置
INTEREST_GRAPH_CONFIG = {
    'max_nodes': 1000,  # 最大节点数
    'decay_factor': 0.95,  # 衰减因子（月级别）
    'similarity_threshold': 0.3,  # 相似度阈值
    'min_frequency': 1,  # 最小频率
    'max_related_terms': 5,  # 返回的最多相关词数
}

# 系统行为配置
SYSTEM_CONFIG = {
    'auto_refinement': True,  # 自动精化低质量结果
    'max_refinement_rounds': 2,  # 最多精化轮数
    'save_state_interval': 10,  # 每N个查询后保存状态
    'auto_evolve_interval': 5,  # 每N个查询后自动演化
}

# 日志配置
LOGGING_CONFIG = {
    'level': 'INFO',  # 日志级别
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'knowledge_search.log',  # 日志文件
    'max_bytes': 10485760,  # 10MB
    'backup_count': 5,  # 备份数量
}

# API密钥（如需要）
API_KEYS = {
    'serpapi': os.getenv('SERPAPI_KEY', ''),  # SerpAPI密钥（可选）
    'google_cse': os.getenv('GOOGLE_CSE_KEY', ''),  # Google CSE密钥（可选）
}

# 合并所有配置
FULL_CONFIG = {
    'device': DEVICE_CONFIG,
    'model': MODEL_CONFIG,
    'search': SEARCH_CONFIG,
    'generation': GENERATION_CONFIG,
    'summarization': SUMMARIZATION_CONFIG,
    'evaluation': EVALUATION_CONFIG,
    'interest_graph': INTEREST_GRAPH_CONFIG,
    'system': SYSTEM_CONFIG,
    'logging': LOGGING_CONFIG,
    'api_keys': API_KEYS,
}


def get_config(key: str = None) -> Dict[str, Any]:
    """获取配置"""
    if key is None:
        return FULL_CONFIG
    return FULL_CONFIG.get(key, {})


def update_config(key: str, value: Any):
    """更新配置"""
    if key in FULL_CONFIG:
        if isinstance(FULL_CONFIG[key], dict) and isinstance(value, dict):
            FULL_CONFIG[key].update(value)
        else:
            FULL_CONFIG[key] = value


def print_config():
    """打印配置信息"""
    import json
    print(json.dumps(FULL_CONFIG, indent=2, ensure_ascii=False, default=str))
