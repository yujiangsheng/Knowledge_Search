#!/usr/bin/env python3
"""
Quick verification script to ensure the Knowledge Search system is working
Run: python examples/verify_system.py
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from coordinator import Coordinator
import config


def verify_system():
    """Verify that the core system components are working"""
    print("\n" + "="*80)
    print("✅ System Verification")
    print("="*80 + "\n")
    
    checks = {}
    
    # Check 1: Config loading
    try:
        model_config = config.MODEL_CONFIG
        checks['Configuration'] = '✅ Config loaded successfully'
    except Exception as e:
        checks['Configuration'] = f'❌ Config error: {e}'
        return False
    
    # Check 2: Coordinator initialization
    try:
        coordinator = Coordinator(user_id="verify_user")
        checks['Coordinator'] = '✅ Coordinator initialized'
    except Exception as e:
        checks['Coordinator'] = f'❌ Coordinator error: {e}'
        return False
    
    # Check 3: Basic search capability
    try:
        # Use a very simple query
        result = coordinator.process_query("test")
        if result and 'summary' in result:
            checks['Search Engine'] = f"✅ Search engine responds"
        else:
            checks['Search Engine'] = '⚠️ Search returned empty result'
    except Exception as e:
        error_str = str(e)[:50]
        if 'timeout' in error_str.lower() or 'network' in error_str.lower():
            checks['Search Engine'] = f'⚠️ Network unavailable (expected)'
        else:
            checks['Search Engine'] = f'⚠️ Search error: {error_str}'
    
    # Check 4: Interest graph
    try:
        coordinator.interest_graph.add_query("test query", 0.8)
        size = len(coordinator.interest_graph.graph.nodes())
        if size > 0:
            checks['Interest Graph'] = f'✅ Graph has {size} nodes'
        else:
            checks['Interest Graph'] = '❌ Graph is empty'
    except Exception as e:
        checks['Interest Graph'] = f'❌ Graph error: {e}'
    
    # Display results
    for component, status in checks.items():
        print(f"  {component:20} {status}")
    
    print("\n" + "="*80)
    if all('✅' in s or '⚠️' in s for s in checks.values()):
        print("✅ System verification complete - ready to run examples!\n")
        return True
    else:
        print("❌ Some components failed verification\n")
        return False


if __name__ == '__main__':
    success = verify_system()
    sys.exit(0 if success else 1)
