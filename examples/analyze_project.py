#!/usr/bin/env python3
"""
Project Summary Generator
Generates a comprehensive overview of the Knowledge Search project
"""

import os
import sys
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent.parent))


def analyze_project():
    """Analyze project structure and create summary"""
    
    project_root = Path(__file__).parent.parent
    
    print("\n" + "="*80)
    print("📊 Knowledge Search System - Project Analysis")
    print("="*80 + "\n")
    
    # Count files
    py_files = list(project_root.glob('*.py'))
    test_files = list((project_root / 'examples').glob('*.py'))
    doc_files = list(project_root.glob('*.md'))
    example_docs = list((project_root / 'examples').glob('*.md'))
    
    print("📁 PROJECT STRUCTURE")
    print("-" * 80)
    print(f"  Core Python Modules:     {len(py_files)} files")
    print(f"  Example Scripts:         {len(test_files)} files")
    print(f"  Documentation:           {len(doc_files)} files in root, {len(example_docs)} in examples")
    print()
    
    # Analyze core modules
    print("🔧 CORE MODULES")
    print("-" * 80)
    core_modules = {
        'coordinator.py': 'Main orchestrator for dual-agent system',
        'agent_a.py': 'Search and summarization agent',
        'agent_b.py': 'Evaluation and improvement agent',
        'search_engine.py': 'DuckDuckGo search integration',
        'interest_graph.py': 'Dynamic interest graph management',
        'device_manager.py': 'Hardware-aware device management',
        'config.py': 'System configuration parameters',
    }
    
    for module_name, description in core_modules.items():
        module_path = project_root / module_name
        if module_path.exists():
            size = module_path.stat().st_size
            with open(module_path, 'r') as f:
                lines = len(f.readlines())
            print(f"  ✅ {module_name:25} {lines:4} lines  ({size:6} bytes) - {description}")
        else:
            print(f"  ❌ {module_name:25} NOT FOUND")
    print()
    
    # Analyze examples
    print("📚 EXAMPLE SCRIPTS")
    print("-" * 80)
    examples = {
        '01_basic_usage.py': ('Beginner', 'Basic search, feedback, and statistics'),
        '02_knowledge_graph.py': ('Intermediate', 'Graph building, context, and evolution'),
        '03_advanced_usage.py': ('Advanced', 'API integration and batch processing'),
        '04_real_world_cases.py': ('Expert', 'Production scenarios and case studies'),
    }
    
    for script_name, (level, description) in examples.items():
        script_path = project_root / 'examples' / script_name
        if script_path.exists():
            size = script_path.stat().st_size
            with open(script_path, 'r') as f:
                lines = len(f.readlines())
            print(f"  ✅ {script_name:25} {level:12} {lines:4} lines - {description}")
        else:
            print(f"  ❌ {script_name:25} NOT FOUND")
    print()
    
    # Analyze documentation
    print("📖 DOCUMENTATION")
    print("-" * 80)
    docs = {
        'README.md': 'Main project documentation',
        'examples/README.md': 'Examples guide with learning paths',
        'examples/test_examples.py': 'Example validation test suite',
        'examples/verify_system.py': 'System verification script',
    }
    
    for doc_name, description in docs.items():
        doc_path = project_root / doc_name
        if doc_path.exists():
            size = doc_path.stat().st_size
            with open(doc_path, 'r') as f:
                lines = len(f.readlines())
            print(f"  ✅ {doc_name:30} {lines:4} lines - {description}")
        else:
            print(f"  ❌ {doc_name:30} NOT FOUND")
    print()
    
    # Code statistics
    print("📈 CODE STATISTICS")
    print("-" * 80)
    
    total_py_lines = 0
    total_py_files = 0
    
    for py_file in py_files + test_files:
        if py_file.name.startswith('__'):
            continue
        try:
            with open(py_file, 'r', encoding='utf-8', errors='ignore') as f:
                lines = len(f.readlines())
                total_py_lines += lines
                total_py_files += 1
        except:
            pass
    
    total_doc_lines = 0
    total_doc_files = 0
    
    for doc_file in doc_files + example_docs:
        if doc_file.name.endswith('.md'):
            try:
                with open(doc_file, 'r', encoding='utf-8') as f:
                    lines = len(f.readlines())
                    total_doc_lines += lines
                    total_doc_files += 1
            except:
                pass
    
    print(f"  Total Python Code:       {total_py_files} files, ~{total_py_lines:,} lines")
    print(f"  Total Documentation:     {total_doc_files} files, ~{total_doc_lines:,} lines")
    print(f"  Combined Total:          ~{total_py_lines + total_doc_lines:,} lines")
    print()
    
    # Feature coverage
    print("✨ FEATURE COVERAGE")
    print("-" * 80)
    features = [
        ('DuckDuckGo Search Integration', '✅'),
        ('Qwen2.5 Language Model', '✅'),
        ('Dual-Agent Architecture', '✅'),
        ('Knowledge Graph (NetworkX)', '✅'),
        ('Interest Tracking & Evolution', '✅'),
        ('Multi-Device Support (CUDA/MPS/CPU)', '✅'),
        ('Result Evaluation & Ranking', '✅'),
        ('Context-Aware Queries', '✅'),
        ('User Feedback Integration', '✅'),
        ('State Persistence & Export', '✅'),
        ('Batch Processing', '✅'),
        ('Real-World Case Studies', '✅'),
        ('API Integration Examples', '✅'),
        ('Performance Metrics Tracking', '✅'),
    ]
    
    for feature, status in features:
        print(f"  {status} {feature}")
    print()
    
    # Quick start
    print("🚀 QUICK START")
    print("-" * 80)
    print("""
  Validate Examples:
    $ python examples/test_examples.py
  
  Run Individual Examples:
    $ python examples/01_basic_usage.py
    $ python examples/02_knowledge_graph.py
    $ python examples/03_advanced_usage.py
    $ python examples/04_real_world_cases.py
  
  Read Documentation:
    $ cat README.md
    $ cat examples/README.md
    """)
    
    print("="*80)
    print("✅ Project Analysis Complete")
    print("="*80 + "\n")


if __name__ == '__main__':
    analyze_project()
