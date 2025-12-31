# 📚 知识搜索系统 - 使用示例

本目录包含知识搜索系统的详细使用示例，涵盖从基础用法到高级应用的所有场景。

## 📖 示例列表

### 1️⃣ [01_basic_usage.py](01_basic_usage.py) - 基础使用 ⭐
**难度**: ⭐☆☆☆☆  
**耗时**: 5-10分钟

学习最基本的功能：
- 简单的搜索和总结
- 执行多个查询
- 带反馈的交互式查询
- 查看系统统计

```bash
python examples/01_basic_usage.py
```

**场景**: 适合初学者快速上手

---

### 2️⃣ [02_knowledge_graph.py](02_knowledge_graph.py) - 知识图谱 ⭐⭐
**难度**: ⭐⭐☆☆☆  
**耗时**: 10-15分钟

深入了解知识图谱功能：
- 构建和查看知识图谱
- 获取查询的上下文
- 系统的演化和自我改进
- 导出和导入系统状态

```bash
python examples/02_knowledge_graph.py
```

**场景**: 学习系统如何组织和利用知识

---

### 3️⃣ [03_advanced_usage.py](03_advanced_usage.py) - 高级用法 ⭐⭐⭐
**难度**: ⭐⭐⭐☆☆  
**耗时**: 15-20分钟

在应用中集成知识搜索：
- 在应用中集成知识搜索API
- 直接使用搜索引擎
- 批量处理多个查询
- 自适应学习流程
- 设备感知的推理

```bash
python examples/03_advanced_usage.py
```

**场景**: 开发者学习如何集成到自己的项目

---

### 4️⃣ [04_real_world_cases.py](04_real_world_cases.py) - 实际应用案例 ⭐⭐⭐⭐
**难度**: ⭐⭐⭐⭐☆  
**耗时**: 20-30分钟

真实场景应用示例：

1. **教育助手** - 在线教育平台的智能答疑
   - 学生问题处理
   - 学习进度追踪
   - 个性化建议

2. **技术支持** - 企业技术支持系统
   - 工单处理
   - 自动解决方案查找
   - 效率分析

3. **研究助手** - 学术研究支持
   - 文献搜索
   - 知识框架构建
   - 研究方向发现

4. **知识库建设** - 企业知识管理
   - 知识组织
   - 关联关系建立
   - 快速检索

5. **持续改进** - 系统自优化
   - 反馈学习
   - 性能改进追踪
   - 质量提升分析

```bash
python examples/04_real_world_cases.py
```

**场景**: 了解系统在实际项目中的应用

---

## 🚀 快速开始

### 选项1: 按顺序学习
```bash
# 基础
python examples/01_basic_usage.py

# 知识图谱
python examples/02_knowledge_graph.py

# 高级
python examples/03_advanced_usage.py

# 实际应用
python examples/04_real_world_cases.py
```

### 选项2: 跳转到你感兴趣的部分
```bash
# 只看基础
python examples/01_basic_usage.py

# 只看实际应用
python examples/04_real_world_cases.py
```

## 📊 示例覆盖的功能

| 功能 | 基础 | 知识图谱 | 高级 | 实际应用 |
|------|------|--------|------|---------|
| 搜索和总结 | ✅ | ✅ | ✅ | ✅ |
| 多个查询 | ✅ | ✅ | ✅ | ✅ |
| 用户反馈 | ✅ | ✅ | ✅ | ✅ |
| 知识图谱 | ❌ | ✅ | ✅ | ✅ |
| 系统统计 | ✅ | ✅ | ✅ | ✅ |
| 状态导入导出 | ❌ | ✅ | ✅ | ⚠️ |
| 批量处理 | ❌ | ❌ | ✅ | ✅ |
| API集成 | ❌ | ❌ | ✅ | ✅ |
| 实际应用场景 | ❌ | ❌ | ❌ | ✅ |

## 🔧 代码片段

### 最小示例 (10行代码)
```python
from coordinator import Coordinator

# 创建系统
coordinator = Coordinator(user_id="my_user")

# 执行查询
result = coordinator.process_query("什么是AI？")

# 获取答案
print(result['summary'])
```

### 带反馈的示例
```python
from coordinator import Coordinator

coordinator = Coordinator()

# 查询
result = coordinator.process_query("什么是机器学习？")

# 提供反馈
coordinator.process_user_feedback("很好，但希望有更多代码示例")

# 第二次查询（系统会改进）
result2 = coordinator.process_query("机器学习的代码实现")
```

### 批量处理
```python
coordinator = Coordinator()

queries = ["Q1", "Q2", "Q3"]
for query in queries:
    result = coordinator.process_query(query)
    print(f"评分: {result['evaluation']['overall_score']:.2f}")
```

## 📚 学习路径

### 初学者 (1小时)
1. 运行 `01_basic_usage.py`
2. 理解基本概念
3. 尝试修改示例代码

### 中级 (2小时)
1. 完成初学者路径
2. 运行 `02_knowledge_graph.py`
3. 运行 `03_advanced_usage.py`
4. 阅读代码注释

### 高级 (3小时+)
1. 完成中级路径
2. 运行 `04_real_world_cases.py`
3. 根据实际需求改写示例
4. 集成到自己的项目

## 💡 最佳实践

### 1. 理解系统设计
```python
# ✅ 好的做法
coordinator = Coordinator(user_id="specific_user")
result = coordinator.process_query(query)

# ❌ 避免
coordinator = Coordinator()  # 每次都用默认用户
```

### 2. 处理错误
```python
# ✅ 好的做法
try:
    result = coordinator.process_query(query)
except Exception as e:
    print(f"错误: {e}")
    # 优雅降级

# ❌ 避免
result = coordinator.process_query(query)  # 忽视错误
```

### 3. 批量操作
```python
# ✅ 好的做法
coordinator = Coordinator()  # 创建一次
for query in queries:
    result = coordinator.process_query(query)  # 重用

# ❌ 避免
for query in queries:
    coordinator = Coordinator()  # 每次都创建
```

### 4. 监测性能
```python
# ✅ 好的做法
stats = coordinator.get_system_performance()
print(f"平均满意度: {stats['average_satisfaction']}")

# ❌ 避免
# 不检查性能指标
```

## 🔍 常见问题

**Q: 示例需要多长时间运行？**
A: 取决于网络速度和硬件。通常 2-30 分钟。首次运行会下载模型。

**Q: 可以离线运行吗？**
A: 搜索功能需要网络。模型下载后可以离线推理。

**Q: 可以修改示例吗？**
A: 完全可以！示例是为了学习而设计的，鼓励修改和实验。

**Q: 如何集成到我的项目？**
A: 参考 `03_advanced_usage.py` 中的集成示例。

## 📞 获取帮助

- 📖 详细文档: 查看 `../KNOWLEDGE_GRAPH_GUIDE.md`
- 💬 问题反馈: 查看 `../QUICK_REFERENCE.md`
- 🔧 技术细节: 查看 `../ARCHITECTURE.md`

## 🎯 下一步

完成示例后，你可以：

1. ✅ 理解系统的基本工作原理
2. ✅ 学会如何在自己的项目中集成
3. ✅ 了解知识图谱的强大功能
4. ✅ 掌握系统的高级使用技巧
5. ✅ 能够处理实际应用场景

---

**系统作者**: Jiangsheng Yu  
**开始学习**: `python examples/01_basic_usage.py`

**祝你学习愉快！** 🚀
