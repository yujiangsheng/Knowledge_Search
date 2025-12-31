#!/usr/bin/env python3
"""
知识图谱可视化工具
展示用户的学习历史和兴趣网络
"""
import json
import sys
from pathlib import Path
from typing import Optional
import networkx as nx
from collections import defaultdict

def load_graph_from_state(state_file: Optional[str] = None) -> dict:
    """加载用户状态中的知识图谱数据"""
    
    # 寻找最新的状态文件
    if state_file is None:
        state_dir = Path.home() / '.knowledge_search'
        state_files = list(state_dir.glob('state_*.json')) if state_dir.exists() else []
        if state_files:
            state_file = str(sorted(state_files)[-1])
        else:
            print("❌ 未找到状态文件。请先运行 `python main.py` 进行查询。")
            return None
    
    try:
        with open(state_file, 'r', encoding='utf-8') as f:
            state = json.load(f)
        return state.get('interest_graph', {})
    except Exception as e:
        print(f"❌ 加载状态文件失败: {e}")
        return None


def build_networkx_graph(graph_data: dict) -> nx.DiGraph:
    """从导出数据构建NetworkX图"""
    G = nx.DiGraph()
    
    nodes = graph_data.get('nodes', {})
    edges = graph_data.get('edges', {})
    
    # 添加节点
    for node_name, node_data in nodes.items():
        G.add_node(node_name, **node_data)
    
    # 添加边
    for edge_key, edge_data in edges.items():
        source, target = edge_key.split('->') if '->' in edge_key else (None, None)
        if source and target:
            G.add_edge(source, target, **edge_data)
    
    return G


def print_ascii_tree(graph_data: dict):
    """打印ASCII格式的知识图谱树"""
    print("\n" + "="*80)
    print("📚 用户知识图谱 (树形展示)")
    print("="*80 + "\n")
    
    nodes = graph_data.get('nodes', {})
    edges = graph_data.get('edges', {})
    
    if not nodes:
        print("📭 图谱为空。请先进行查询。\n")
        return
    
    # 找根节点（入度为0的节点）
    in_degree = defaultdict(int)
    out_degree = defaultdict(int)
    
    for edge_key in edges.keys():
        if '->' in edge_key:
            source, target = edge_key.split('->')
            in_degree[target] += 1
            out_degree[source] += 1
    
    roots = [node for node in nodes.keys() if in_degree[node] == 0]
    if not roots:
        roots = list(nodes.keys())[:1]
    
    visited = set()
    
    def print_node_tree(node, prefix="", is_last=True, depth=0, max_depth=3):
        if node in visited or depth > max_depth:
            return
        
        visited.add(node)
        
        node_data = nodes.get(node, {})
        freq = node_data.get('frequency', 0)
        score = node_data.get('importance_score', 0)
        
        # 打印当前节点
        connector = "└── " if is_last else "├── "
        print(f"{prefix}{connector}🔹 {node}")
        print(f"{prefix}{'    ' if is_last else '│   '}   频率:{freq} | 分数:{score:.2f}")
        
        # 找子节点
        child_edges = [e for e in edges.keys() if e.startswith(node + '->')]
        children = [e.split('->')[1] for e in child_edges if '->' in e]
        children = [c for c in children if c not in visited]
        
        # 打印子节点
        for i, child in enumerate(children):
            is_child_last = (i == len(children) - 1)
            extension = "    " if is_last else "│   "
            print_node_tree(child, prefix + extension, is_child_last, depth + 1, max_depth)
    
    # 打印树
    for i, root in enumerate(roots):
        is_last = (i == len(roots) - 1)
        print_node_tree(root, "", is_last)
    
    print()


def print_graph_statistics(graph_data: dict):
    """打印图统计信息"""
    print("\n" + "="*80)
    print("📊 知识图谱统计")
    print("="*80 + "\n")
    
    nodes = graph_data.get('nodes', {})
    edges = graph_data.get('edges', {})
    query_history = graph_data.get('query_history', [])
    
    print(f"📈 基本信息:")
    print(f"   总节点数: {len(nodes)}")
    print(f"   总边数: {len(edges)}")
    print(f"   总查询数: {len(query_history)}")
    
    if nodes:
        # 按频率排序
        sorted_nodes = sorted(
            nodes.items(),
            key=lambda x: x[1].get('frequency', 0),
            reverse=True
        )
        
        print(f"\n🏆 热门话题 (前10):")
        for i, (name, data) in enumerate(sorted_nodes[:10], 1):
            freq = data.get('frequency', 0)
            score = data.get('importance_score', 0)
            print(f"   {i:2d}. {name:<20} 频率:{freq:3d} | 重要性:{score:.2f}")
    
    if edges:
        print(f"\n🔗 关键关系 (按强度排序):")
        sorted_edges = sorted(
            edges.items(),
            key=lambda x: x[1].get('weight', 0),
            reverse=True
        )
        
        for i, (edge_key, edge_data) in enumerate(sorted_edges[:10], 1):
            weight = edge_data.get('weight', 0)
            if '->' in edge_key:
                source, target = edge_key.split('->')
                print(f"   {i:2d}. {source} → {target}")
                print(f"       强度:{weight:.2f} | 次数:{edge_data.get('interaction_count', 0)}")
    
    if query_history:
        print(f"\n📋 最近查询:")
        for i, q in enumerate(query_history[-5:][::-1], 1):
            query = q.get('query', '')[:50]
            satisfaction = q.get('satisfaction', 0)
            print(f"   {i}. {query} [满意度:{satisfaction:.2f}]")
    
    print()


def print_graph_matrix(graph_data: dict):
    """打印邻接矩阵"""
    print("\n" + "="*80)
    print("🔲 知识关系矩阵 (邻接矩阵)")
    print("="*80 + "\n")
    
    nodes = graph_data.get('nodes', {})
    edges = graph_data.get('edges', {})
    
    if not nodes:
        print("(空图)\n")
        return
    
    node_list = list(nodes.keys())[:15]  # 最多15个节点
    
    # 创建矩阵
    matrix = {}
    for source in node_list:
        matrix[source] = {}
        for target in node_list:
            edge_key = f"{source}->{target}"
            weight = edges.get(edge_key, {}).get('weight', 0)
            matrix[source][target] = weight
    
    # 打印矩阵
    header = "     " + "".join(f"{n[:3]:>5}" for n in node_list)
    print(header)
    print("   " + "-" * (len(node_list) * 5 + 2))
    
    for source in node_list:
        row = f"{source[:3]:>3} |"
        for target in node_list:
            weight = matrix[source][target]
            if weight == 0:
                row += "    ."
            else:
                row += f"{weight:5.1f}"
        print(row)
    
    print()


def print_graph_ascii_art(graph_data: dict):
    """打印简单的ASCII艺术表示"""
    print("\n" + "="*80)
    print("🎨 知识图谱可视化")
    print("="*80 + "\n")
    
    nodes = graph_data.get('nodes', {})
    edges = graph_data.get('edges', {})
    
    if not nodes:
        print("(空图)\n")
        return
    
    # 获取核心节点
    top_nodes = sorted(
        nodes.items(),
        key=lambda x: x[1].get('frequency', 0),
        reverse=True
    )[:5]
    
    print("📌 核心知识节点:\n")
    
    for i, (name, data) in enumerate(top_nodes, 1):
        freq = data.get('frequency', 0)
        score = data.get('importance_score', 0)
        
        # 绘制条形图
        bar_length = int(freq / 2)
        bar = "█" * bar_length + "░" * max(0, 15 - bar_length)
        
        print(f"  {i}. {name:<15} {bar} {freq}")
    
    print()
    
    # 绘制连接关系
    print("🔗 节点关系连接:\n")
    
    top_edges = sorted(
        edges.items(),
        key=lambda x: x[1].get('weight', 0),
        reverse=True
    )[:10]
    
    for i, (edge_key, edge_data) in enumerate(top_edges, 1):
        if '->' in edge_key:
            source, target = edge_key.split('->')
            weight = edge_data.get('weight', 0)
            
            # 绘制箭头
            arrow_length = min(3, int(weight))
            arrow = "─" * arrow_length + ">"
            
            print(f"  {source:<12} {arrow:<5} {target:<12} (强度:{weight:.2f})")
    
    print()


def print_timeline(graph_data: dict):
    """打印查询时间线"""
    print("\n" + "="*80)
    print("⏱️  查询时间线")
    print("="*80 + "\n")
    
    query_history = graph_data.get('query_history', [])
    
    if not query_history:
        print("(暂无查询历史)\n")
        return
    
    for i, q in enumerate(query_history[-10:][::-1], 1):
        query = q.get('query', '')
        timestamp = q.get('timestamp', '')[:19]
        satisfaction = q.get('satisfaction', 0)
        results = q.get('results_count', 0)
        
        # 显示满意度
        stars = "⭐" * int(satisfaction * 5)
        
        print(f"{i:2d}. [{timestamp}] {query}")
        print(f"    结果数:{results} {stars}\n")
    
    print()


def main():
    """主函数"""
    print("\n🎯 知识搜索系统 - 知识图谱可视化\n")
    
    # 加载图谱数据
    state_file = sys.argv[1] if len(sys.argv) > 1 else None
    graph_data = load_graph_from_state(state_file)
    
    if graph_data is None:
        print("\n💡 提示: 使用方式:")
        print("  python show_knowledge_graph.py [状态文件路径]")
        print("\n  例如:")
        print("  python main.py")
        print("  > query 什么是人工智能")
        print("  > stats")
        print("  python show_knowledge_graph.py\n")
        sys.exit(1)
    
    # 显示各种视图
    print_graph_statistics(graph_data)
    print_ascii_tree(graph_data)
    print_graph_ascii_art(graph_data)
    print_graph_matrix(graph_data)
    print_timeline(graph_data)
    
    print("="*80)
    print("✨ 知识图谱展示完成！")
    print("="*80 + "\n")


if __name__ == '__main__':
    main()
