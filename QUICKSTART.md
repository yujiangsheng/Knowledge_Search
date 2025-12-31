"""
快速开始指南 - 详细的使用说明
"""

# ============================================================================
# 知识搜索双智能体系统 - 快速开始指南
# ============================================================================

"""
本指南将帮助你快速上手这个系统。

## 目录
1. 环境安装
2. 基础使用
3. 高级功能
4. API参考
5. 常见问题
6. 最佳实践
"""

# ============================================================================
# 1. 环境安装
# ============================================================================

"""
### 1.1 系统要求
- Python 3.8+
- 至少 4GB RAM
- （可选）GPU支持 (NVIDIA/Apple Silicon)

### 1.2 安装步骤

# 克隆或下载项目
cd Knowledge_Search

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\\Scripts\\activate

# 安装依赖
pip install -r requirements.txt

# 首次运行会自动下载Qwen模型（约1.5GB）
"""

# ============================================================================
# 2. 基础使用
# ============================================================================

"""
### 2.1 交互式模式（最简单）

运行：
  python main.py

然后输入命令：
  > query 什么是人工智能？

等待搜索、总结和评估完成...

### 2.2 快速演示

运行：
  python main.py --demo

展示系统的完整功能，包括：
- 两个演示查询
- 兴趣图谱构建
- 系统演化演示

### 2.3 单次查询

运行：
  python main.py --query "机器学习是什么？"

返回搜索结果和总结，然后退出。

### 2.4 指定用户

不同用户维护独立的兴趣图谱：
  python main.py --user alice
  python main.py --user bob

这样alice和bob有不同的知识图谱。
"""

# ============================================================================
# 3. 高级功能
# ============================================================================

"""
### 3.1 程序化使用（代码集成）

from coordinator import Coordinator

# 创建协调器
coordinator = Coordinator("myuser")

# 执行查询
result = coordinator.process_query("什么是量子计算？")

# 访问结果
print(f"总结: {result['summary']}")
print(f"评分: {result['evaluation']['overall_score']}")
print(f"是否精化了: {result['was_refined']}")

# 提供反馈
coordinator.process_user_feedback("很好，但希望更多细节")

# 触发演化
evolution = coordinator.evolve()

# 导出状态
state = coordinator.export_state()


### 3.2 访问兴趣图谱

# 获取相关术语
related = coordinator.interest_graph.get_related_terms("深度学习", top_k=5)
print(f"相关词: {related}")

# 获取查询上下文
context = coordinator.interest_graph.get_context_for_query("神经网络")
print(f"相关术语: {context['related_terms']}")
print(f"建议优化: {context['suggested_refinements']}")
print(f"相似过去查询: {context['similar_past_queries']}")

# 查看统计
stats = coordinator.interest_graph.get_statistics()
print(f"节点数: {stats['total_nodes']}")
print(f"顶级词汇: {stats['top_nodes']}")


### 3.3 性能分析

# 获取系统性能
perf = coordinator.get_system_performance()
print(f"总查询数: {perf['total_queries']}")
print(f"平均满意度: {perf['average_satisfaction']:.2f}")
print(f"平均精化次数: {perf['average_refinements']:.2f}")
print(f"质量趋势: {perf['quality_trend']}")


### 3.4 批量处理

queries = [
    "什么是机器学习？",
    "深度学习和机器学习的区别是什么？",
    "如何开始学习AI？"
]

for query in queries:
    print(f"\\n处理: {query}")
    result = coordinator.process_query(query)
    print(f"评分: {result['evaluation']['overall_score']:.2f}")

# 最后触发演化
coordinator.evolve()
coordinator.export_state()
"""

# ============================================================================
# 4. 交互命令参考
# ============================================================================

"""
### 4.1 查询命令

> query <查询内容>

例子:
  > query 什么是自然语言处理？
  > query 如何使用Python进行数据分析？

结果显示:
  - 搜索结果（5个来源）
  - AI总结
  - 评估评分和建议


### 4.2 反馈命令

> feedback <反馈内容>

例子:
  > feedback 答案很好，清晰准确
  > feedback 需要更多代码示例
  > feedback 不准确，需要更新

作用:
  - 改进智能体B的评估
  - 更新兴趣图谱权重
  - 指导智能体A改进


### 4.3 查看命令

> history          # 显示查询历史
> stats            # 显示统计信息
> help             # 显示帮助


### 4.4 系统命令

> evolve           # 触发系统演化
> export           # 导出系统状态
> import <文件>    # 导入系统状态
> clear            # 清除历史
> quit/exit        # 退出


### 4.5 完整交互示例

$ python main.py --user alice

> query 什么是循环神经网络？
[搜索、总结、评估...]

> feedback 信息很详细，但希望有图示

> query RNN有哪些应用？
[使用兴趣图谱增强搜索...]

> stats
[显示兴趣图谱统计]

> evolve
[系统学习和改进]

> export
[保存alice的所有数据]

> quit
"""

# ============================================================================
# 5. API 参考
# ============================================================================

"""
### 5.1 核心类

#### DeviceManager
自动检测和管理计算设备（GPU/MPS/CPU）

方法:
  get_device() -> torch.device
  get_device_info() -> dict


#### ModelManager
管理Qwen模型的加载和推理

方法:
  generate(prompt, max_length=512, temperature=0.7) -> str
  summarize(text, max_length=256) -> str


#### SearchEngine
集成搜索功能

方法:
  search(query, max_results=5) -> List[Dict]
  get_page_content(url) -> str


#### AgentA
搜索和总结智能体

方法:
  search_and_summarize(query, max_results=5) -> SearchAndSummaryResult
  refine_search(query, feedback, max_results=5) -> SearchAndSummaryResult
  get_search_history() -> List[SearchAndSummaryResult]


#### AgentB
评估和改进智能体

方法:
  evaluate_result(query, search_results, summary, feedback) -> EvaluationResult
  get_improvement_guidance(evaluation) -> Dict
  self_improve() -> Dict
  get_evaluation_summary() -> Dict


#### InterestGraph
用户兴趣知识图谱

方法:
  add_query(query, search_results_count, user_satisfaction)
  get_related_terms(query, top_k=5) -> List[str]
  get_context_for_query(query) -> Dict
  record_user_feedback(query, feedback, satisfaction)
  evolve()
  get_statistics() -> Dict
  export() -> Dict
  import_data(data)


#### Coordinator
双智能体协调器

方法:
  process_query(query, max_search_results=5, allow_refinement=True) -> Dict
  process_user_feedback(feedback) -> Dict
  evolve() -> Dict
  get_system_performance() -> Dict
  export_state() -> Dict
  import_state(state)


### 5.2 数据结构

SearchAndSummaryResult:
  - query: str
  - search_results: List[SearchResult]
  - summary: str
  - confidence: float
  - timestamp: str
  - search_depth: int


EvaluationResult:
  - satisfaction: float
  - clarity: float
  - accuracy: float
  - completeness: float
  - overall_score: float
  - issues: List[str]
  - suggestions: List[str]
  - timestamp: str
"""

# ============================================================================
# 6. 常见问题 (FAQ)
# ============================================================================

"""
### Q1: 模型怎样下载？
A: 首次调用时自动下载到 ~/.cache/huggingface/
  可在 config.py 中修改缓存目录。

### Q2: 搜索结果不好怎样办？
A: 
  1. 尝试更具体的查询词
  2. 在反馈中明确说明问题
  3. 系统会自动学习并改进

### Q3: 如何加速搜索？
A:
  1. 使用GPU: 自动检测，无需配置
  2. 减少 max_results 参数
  3. 利用缓存（相同查询不重复搜索）

### Q4: 兴趣图谱可以做什么？
A:
  1. 优化搜索查询
  2. 发现关键词关系
  3. 预测下一个查询
  4. 个性化搜索结果

### Q5: 如何在多台设备间同步？
A:
  1. 导出状态: > export
  2. 转移 JSON 文件
  3. 在另一台机器导入: > import file.json

### Q6: 评估规则可以修改吗？
A: 是的，在 agent_b.py 中修改 _evaluate_* 方法

### Q7: 如何添加新的搜索引擎？
A: 在 search_engine.py 中添加新方法，修改 search() 调用

### Q8: 系统占用多少内存？
A:
  - 基础系统: ~1GB
  - Qwen模型: ~1.5GB
  - 兴趣图谱: ~10-100MB（取决于查询数量）
"""

# ============================================================================
# 7. 最佳实践
# ============================================================================

"""
### 7.1 提高搜索质量

1. 查询词选择:
   ✓ 具体而清晰
   ✓ 使用领域术语
   ✗ 太宽泛或歧义

2. 反馈给出:
   ✓ 具体指出问题
   ✓ 给出改进方向
   ✗ 模糊的好/坏评价

3. 定期演化:
   ✓ 每10-20个查询后触发一次
   ✓ 让系统学习和改进
   ✗ 频繁演化可能不稳定


### 7.2 管理兴趣图谱

1. 备份:
   定期导出系统状态
   > export

2. 清理:
   如果图太大，清空历史
   > clear
   然后 > export

3. 分析:
   查看 top_nodes 了解主要兴趣
   > stats


### 7.3 程序集成建议

from coordinator import Coordinator

# 为不同用户创建不同实例
coordinators = {
    'user1': Coordinator('user1'),
    'user2': Coordinator('user2'),
}

# 批量处理
for user_id, coord in coordinators.items():
    # 处理用户查询...
    pass

# 定期保存
import json
for user_id, coord in coordinators.items():
    with open(f'{user_id}_state.json', 'w') as f:
        json.dump(coord.export_state(), f)


### 7.4 性能优化

1. 使用GPU:
   - 自动检测，无需配置
   - NVIDIA: CUDA
   - Apple Silicon: MPS

2. 缓存利用:
   - 相同查询自动使用缓存
   - 减少API调用

3. 批量查询:
   - 一次性处理多个查询后导出
   - 减少磁盘I/O
"""

# ============================================================================
# 8. 架构理解
# ============================================================================

"""
### 8.1 数据流

用户输入
  ↓
Coordinator (协调器)
  ↓
Agent A (搜索+总结)
  │
  └─→ SearchEngine (搜索)
  │
  └─→ LLM (总结)
  ↓
Agent B (评估+改进)
  │
  └─→ Evaluate (评估)
  │
  └─→ Suggest (建议)
  ↓
质量检查 (Quality Check)
  ├─ 高质量 → 返回结果
  └─ 低质量 → Agent A 精化
  ↓
InterestGraph (更新)
  │
  └─→ 添加节点和边
  │
  └─→ 更新权重
  ↓
输出给用户


### 8.2 演化机制

定期 (每N个查询):
  ↓
  Coordinator.evolve()
  ├─ InterestGraph.evolve()
  │  ├─ 衰减旧节点
  │  ├─ 识别聚类
  │  └─ 剪枝低质量
  │
  └─ AgentB.self_improve()
     ├─ 分析评估历史
     ├─ 优化策略
     └─ 提升有效性
  ↓
系统变更聪慧


### 8.3 反馈循环

Query #1 → Evaluate → Score 0.65
  ↓ (Feedback)
Agent B 自我改进
  ↓
Query #2 → Evaluate → Score 0.75 (改进！)
  ↓ (Feedback)
Interest Graph 演化
  ↓
Query #3 → Evaluate → Score 0.82 (进一步改进！)
"""

# ============================================================================
# 9. 下一步
# ============================================================================

"""
现在你已经理解了系统，可以：

1. 运行 demo 看看效果:
   python main.py --demo

2. 开始交互式使用:
   python main.py

3. 集成到你的项目:
   from coordinator import Coordinator

4. 阅读源代码理解细节
   
5. 修改和扩展功能

祝你使用愉快！
"""

if __name__ == '__main__':
    print(__doc__)
