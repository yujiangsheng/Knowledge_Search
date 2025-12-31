# 🤖 知识搜索双智能体系统

**双智能体 + 实时搜索 + LLM总结 + 自动精化**

## ⚡ 快速开始 (30秒)

```bash
pip install -r requirements.txt
python quick_demo.py
```

## 📚 核心组件

| 模块 | 功能 |
|------|------|
| **agent_a.py** | 搜索 + LLM总结 |
| **agent_b.py** | 评估 + 改进建议 |
| **coordinator.py** | 双智能体协作 |
| **search_engine.py** | 多引擎搜索 + 内容提取 |
| **device_manager.py** | 设备检测 + 模型加载 |
| **interest_graph.py** | 知识图谱 + 关系追踪 |

## 🎮 演示程序

```bash
python quick_demo.py       # 快速演示 (30秒, 无需下载)
python demo.py             # 完整演示 (4-5分钟)
python demo_knowledge_graph.py  # 知识图谱演示
python main.py             # 交互模式
```

## 💻 编程使用

```python
from coordinator import Coordinator

coordinator = Coordinator()
result = coordinator.process_query("什么是人工智能？")
print(result['summary'])
```

## � 使用示例

详细的使用示例请查看 [examples/](examples/) 目录：

| 示例 | 难度 | 说明 |
|------|------|------|
| [01_basic_usage.py](examples/01_basic_usage.py) | ⭐ | 基础搜索和总结 |
| [02_knowledge_graph.py](examples/02_knowledge_graph.py) | ⭐⭐ | 知识图谱构建和使用 |
| [03_advanced_usage.py](examples/03_advanced_usage.py) | ⭐⭐⭐ | 高级API集成 |
| [04_real_world_cases.py](examples/04_real_world_cases.py) | ⭐⭐⭐⭐ | 实际应用案例 |

快速运行示例：
```bash
python examples/01_basic_usage.py
```

## �📖 文档

| 文档 | 说明 |
|------|------|| [OPTIMIZATION_SUMMARY.md](OPTIMIZATION_SUMMARY.md) | ✨ **项目优化总结** - 代码统计、优化成果、学习路径 |
| [examples/README.md](examples/README.md) | 📚 **示例使用指南** - 详细学习路径和最佳实践 || [QUICKSTART.md](QUICKSTART.md) | 详细入门 |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 系统设计 |
| [KNOWLEDGE_GRAPH_GUIDE.md](KNOWLEDGE_GRAPH_GUIDE.md) | 📚 知识图谱可视化 |
| [DEMO_GUIDE.md](DEMO_GUIDE.md) | 演示说明 |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | API参考 |
| [DEPLOYMENT.md](DEPLOYMENT.md) | 部署指南 |

## ✨ 特性

✅ 双智能体架构 | ✅ Qwen2.5模型 | ✅ 自动精化 | ✅ 多设备支持 | ✅ 生产就绪

## 📋 系统要求

- Python 3.8+ | RAM 4GB+ | 网络连接 | 可选: GPU (CUDA/MPS)

---

## 👨‍💻 作者和维护者

**系统作者**: Jiangsheng Yu  
**维护状态**: 活跃维护中  
**许可证**: MIT

详见 [AUTHORS.md](AUTHORS.md)

---

**更多信息**: 见 [QUICKSTART.md](QUICKSTART.md)
