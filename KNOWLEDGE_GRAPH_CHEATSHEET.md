# 🎯 知识图谱快速参考 - 5分钟上手

## 三秒入门

```bash
python demo_knowledge_graph.py
```

## 五分钟上手

### 1. 交互式使用 (推荐)
```bash
python main.py

# 在命令行执行:
> query 您的问题
> graph              # 📊 查看知识图谱
> stats              # 查看统计
> history            # 查看历史
> feedback 您的反馈   # 提供反馈
> quit
```

### 2. 演示程序
```bash
python demo_knowledge_graph.py
```

### 3. 详细可视化
```bash
python show_knowledge_graph.py
```

## 知识图谱包含的信息

| 内容 | 说明 |
|------|------|
| **节点** | 学过的知识点和概念 |
| **边** | 知识点之间的关系 |
| **频率** | 出现的次数 |
| **重要性** | 在知识网络中的重要程度 |
| **满意度** | 学习满意度评分 |

## 5种可视化视图

1. **📊 统计视图** - 数字和排序
2. **🌳 树形视图** - 层级结构
3. **🔲 矩阵视图** - 关系强度
4. **🎨 艺术视图** - 条形图和箭头
5. **⏱️ 时间线** - 学习历史

## main.py 中的所有命令

```
query <问题>     - 搜索和查询
graph           - 显示知识图谱 ⭐ NEW
stats           - 显示统计
history         - 显示历史
feedback <反馈> - 提供反馈
evolve          - 系统演化
export          - 导出数据
import <文件>   - 导入数据
clear           - 清除历史
help            - 显示帮助
quit/exit       - 退出
```

## 常见工作流

### 学习新话题
```bash
> query 什么是深度学习？
> feedback 很好，希望有代码示例
> query 深度学习的代码实现
> graph          # 查看学习过程
```

### 追踪进度
```bash
> query [第1个问题]
> query [第2个问题]
> query [第3个问题]
> stats          # 查看统计
> graph          # 查看网络
```

### 导出和分析
```bash
> query [多个查询...]
> export         # 导出状态
> quit

python show_knowledge_graph.py  # 深度分析
```

## 文档导航

| 级别 | 文档 | 内容 |
|------|------|------|
| ⭐⭐⭐ | KNOWLEDGE_GRAPH_QUICK_START.md | 本卡 |
| ⭐⭐ | KNOWLEDGE_GRAPH_GUIDE.md | 详细指南 |
| ⭐ | KNOWLEDGE_GRAPH_FEATURES.md | 技术细节 |

---

**💡 最快开始方式：** `python main.py` → `> query 您的问题` → `> graph`

**📚 详细文档：** `cat KNOWLEDGE_GRAPH_GUIDE.md`
