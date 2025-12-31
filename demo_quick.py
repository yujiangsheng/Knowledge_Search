#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速演示 - 展示智能体A如何回答用户问题
演示智能体A给出答案的核心功能
"""

import logging
import sys
from pathlib import Path

# 配置路径
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

from coordinator import Coordinator
try:
    from utils.colors import Colors
except ImportError:
    class Colors:
        BOLD = '\033[1m'
        RED = '\033[91m'
        GREEN = '\033[92m'
        YELLOW = '\033[93m'
        BLUE = '\033[94m'
        CYAN = '\033[96m'
        ENDC = '\033[0m'

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def print_section(title):
    """打印分隔线"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 80}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.BLUE}{title:^80}{Colors.ENDC}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 80}{Colors.ENDC}\n")

def print_subsection(title):
    """打印子标题"""
    print(f"{Colors.BOLD}{Colors.CYAN}➤ {title}{Colors.ENDC}")
    print(f"{Colors.CYAN}{'-' * 80}{Colors.ENDC}")

def main():
    """主函数"""
    print_section("🤖 知识搜索双智能体系统 - 快速演示")
    print("本演示展示：智能体A如何搜索信息并给出答案\n")
    
    # 初始化协调器
    print("正在初始化系统...")
    coordinator = Coordinator()
    print(f"{Colors.GREEN}✅ 系统初始化完成{Colors.ENDC}\n")
    
    # 准备查询
    queries = [
        "什么是人工智能？",
        "机器学习的主要应用有哪些？"
    ]
    
    # 处理每个查询
    for idx, query in enumerate(queries, 1):
        print_section(f"查询 {idx}: {query}")
        
        # 显示用户问题
        print_subsection(f"👤 用户问题")
        print(f"{Colors.BOLD}{Colors.YELLOW}{query}{Colors.ENDC}\n")
        
        print(f"{Colors.CYAN}正在处理...{Colors.ENDC}\n")
        
        # 执行查询
        result = coordinator.process_query(query)
        
        # 显示智能体A的搜索结果
        search_results = result.get('search_results', [])
        print_subsection("🔍 智能体A的搜索结果（用于回答问题）")
        print(f"{Colors.CYAN}找到 {len(search_results)} 条相关信息{Colors.ENDC}\n")
        
        for i, res in enumerate(search_results[:2], 1):  # 只显示前两个结果
            print(f"{Colors.BOLD}[搜索结果 {i}]{Colors.ENDC}")
            print(f"  {Colors.CYAN}标题:{Colors.ENDC} {res.get('title', 'N/A')[:70]}")
            snippet = res.get('snippet', '')[:80]
            if snippet:
                print(f"  {Colors.CYAN}摘要:{Colors.ENDC} {snippet}...\n")
        
        # 显示智能体A的答案
        summary = result.get('summary', '')
        print_subsection("💡 智能体A的答案")
        if summary:
            print(f"{summary}\n")
        else:
            print(f"{Colors.YELLOW}(生成中...){Colors.ENDC}\n")
        print(f"{Colors.GREEN}✅ 智能体A已生成答案{Colors.ENDC}\n")
        
        # 显示评估
        evaluation = result.get('evaluation', {})
        score = evaluation.get('overall_score', 0)
        print_subsection("⭐ 智能体B的评估")
        print(f"{Colors.BOLD}总体评分: {score:.2f}/1.0{Colors.ENDC}")
        
        issues = evaluation.get('identified_issues', [])
        if issues:
            print(f"\n{Colors.YELLOW}识别的问题:{Colors.ENDC}")
            for issue in issues[:3]:
                print(f"  • {issue}")
        
        suggestions = evaluation.get('improvement_suggestions', [])
        if suggestions:
            print(f"\n{Colors.YELLOW}改进建议:{Colors.ENDC}")
            for suggestion in suggestions[:2]:
                print(f"  • {suggestion}")
        
        print(f"\n{Colors.GREEN}✅ 查询 {idx} 完成！{Colors.ENDC}\n")
    
    # 总结
    print_section("🎯 演示完成")
    print(f"""
{Colors.BOLD}{Colors.GREEN}演示总结:{Colors.ENDC}

✅ 系统成功展示了双智能体协作：
  1. 智能体A执行网络搜索找到相关信息
  2. 智能体A从搜索结果中提取和总结内容
  3. 智能体A给出答案（Answer Synthesis）
  4. 智能体B评估答案的质量
  5. 智能体B提供改进建议

{Colors.BOLD}{Colors.CYAN}关键特点:{Colors.ENDC}
  • 完全自动化的知识检索和合成
  • 基于多维评估标准的质量保证
  • 自动迭代改进机制
  • 支持中英文查询
    """)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}演示被中断{Colors.ENDC}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}错误: {e}{Colors.ENDC}")
        sys.exit(1)
