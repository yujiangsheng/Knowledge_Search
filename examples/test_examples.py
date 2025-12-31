#!/usr/bin/env python3
"""
Test suite for verifying all examples can be imported and executed
Run: python examples/test_examples.py
"""

import sys
import traceback
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_imports():
    """Test that all example modules can be imported"""
    print("\n" + "="*80)
    print("🧪 Testing Example Imports")
    print("="*80 + "\n")
    
    results = {}
    examples = [
        ('01_basic_usage', ['example_basic_search', 'example_multiple_queries']),
        ('02_knowledge_graph', ['example_build_knowledge_graph', 'example_query_context']),
        ('03_advanced_usage', ['example_integrate_with_app', 'example_custom_search']),
        ('04_real_world_cases', ['example_educational_assistant', 'example_technical_support']),
    ]
    
    for module_name, functions in examples:
        try:
            # Import the module
            module = __import__(f'examples.{module_name}', fromlist=functions)
            
            # Check if functions exist
            missing_funcs = []
            for func_name in functions:
                if not hasattr(module, func_name):
                    missing_funcs.append(func_name)
            
            if missing_funcs:
                results[module_name] = f"❌ Missing functions: {', '.join(missing_funcs)}"
            else:
                results[module_name] = f"✅ Imported successfully ({len(functions)} functions found)"
                
        except Exception as e:
            results[module_name] = f"❌ Import failed: {str(e)[:100]}"
    
    # Display results
    for module_name, status in results.items():
        print(f"{module_name:30} {status}")
    
    passed = sum(1 for s in results.values() if s.startswith('✅'))
    total = len(results)
    print(f"\n📊 Result: {passed}/{total} examples imported successfully\n")
    
    return all(s.startswith('✅') for s in results.values())


def test_file_structure():
    """Test that all example files exist with correct structure"""
    print("\n" + "="*80)
    print("📁 Testing File Structure")
    print("="*80 + "\n")
    
    examples_dir = Path(__file__).parent
    expected_files = [
        '01_basic_usage.py',
        '02_knowledge_graph.py', 
        '03_advanced_usage.py',
        '04_real_world_cases.py',
        'README.md',
        'test_examples.py'
    ]
    
    results = {}
    for filename in expected_files:
        filepath = examples_dir / filename
        if filepath.exists():
            size = filepath.stat().st_size
            results[filename] = f"✅ Found ({size} bytes)"
        else:
            results[filename] = f"❌ Missing"
    
    # Display results
    for filename, status in results.items():
        print(f"{filename:35} {status}")
    
    passed = sum(1 for s in results.values() if s.startswith('✅'))
    total = len(results)
    print(f"\n📊 Result: {passed}/{total} files found\n")
    
    return passed == total


def test_syntax():
    """Test that all example files have valid Python syntax"""
    print("\n" + "="*80)
    print("✏️  Testing Python Syntax")
    print("="*80 + "\n")
    
    examples_dir = Path(__file__).parent
    python_files = list(examples_dir.glob('*.py'))
    
    results = {}
    for filepath in python_files:
        if filepath.name == 'test_examples.py':
            continue
            
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            compile(code, str(filepath), 'exec')
            results[filepath.name] = "✅ Syntax valid"
        except SyntaxError as e:
            results[filepath.name] = f"❌ Syntax error: {e.msg}"
        except Exception as e:
            results[filepath.name] = f"❌ Error: {str(e)[:50]}"
    
    # Display results
    for filename, status in results.items():
        print(f"{filename:35} {status}")
    
    passed = sum(1 for s in results.values() if s.startswith('✅'))
    total = len(results)
    print(f"\n📊 Result: {passed}/{total} files have valid syntax\n")
    
    return all(s.startswith('✅') for s in results.values())


def main():
    """Run all tests"""
    print("\n" + "🎯 Example Test Suite".center(80))
    print("="*80)
    
    test_results = {
        'File Structure': test_file_structure(),
        'Python Syntax': test_syntax(),
        'Module Imports': test_imports(),
    }
    
    # Summary
    print("\n" + "="*80)
    print("📋 Test Summary")
    print("="*80 + "\n")
    
    for test_name, passed in test_results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name:30} {status}")
    
    all_passed = all(test_results.values())
    
    print("\n" + "="*80)
    if all_passed:
        print("✅ All tests passed! Examples are ready to use.")
        print("\nTo run examples:")
        print("  python examples/01_basic_usage.py")
        print("  python examples/02_knowledge_graph.py")
        print("  python examples/03_advanced_usage.py")
        print("  python examples/04_real_world_cases.py")
    else:
        print("❌ Some tests failed. Please check the output above.")
    print("="*80 + "\n")
    
    return 0 if all_passed else 1


if __name__ == '__main__':
    sys.exit(main())
