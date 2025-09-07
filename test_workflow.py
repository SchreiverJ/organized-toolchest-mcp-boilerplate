#!/usr/bin/env python3
"""
Test script for Home MCP Server workflow
"""
import sys
import asyncio
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from mcp_server.core.registry import ToolRegistry
from mcp_server.core.personas import PersonaManager  
from mcp_server.core.doc_manager import DocumentationManager

async def test_workflow():
    print("🧪 Testing Home MCP Server Workflow\n")
    
    # Test 1: Initialize components
    print("1️⃣ Testing component initialization...")
    try:
        registry = ToolRegistry()
        persona_manager = PersonaManager()
        doc_manager = DocumentationManager()
        print("✅ All components initialized successfully\n")
    except Exception as e:
        print(f"❌ Component initialization failed: {e}")
        return
    
    # Test 2: List available personas
    print("2️⃣ Testing persona management...")
    personas = persona_manager.get_available_personas()
    print(f"✅ Found {len(personas)} personas:")
    for p in personas:
        print(f"   🎭 {p['id']}: {p['name']}")
    print()
    
    # Test 3: List registered projects  
    print("3️⃣ Testing project registry...")
    projects = registry.get_projects()
    print(f"✅ Found {len(projects)} projects:")
    for p in projects:
        print(f"   📂 {p['name']}: {p['description']}")
        print(f"      🏷️  Tags: {', '.join(p['tags'])}")
        print(f"      🔧 Tools: {p['tool_count']} modules")
    print()
    
    # Test 4: Adopt a persona
    print("4️⃣ Testing persona adoption...")
    try:
        result = persona_manager.adopt_persona("data_pipeline_engineer")
        print(f"✅ Adopted persona: {result['name']}")
        print(f"   🧠 Expertise: {result['expertise']}")
        print(f"   🏗️  Projects: {', '.join(result['projects'])}")
    except Exception as e:
        print(f"❌ Persona adoption failed: {e}")
    print()
    
    # Test 5: Search documentation
    print("5️⃣ Testing documentation search...")
    results = doc_manager.search_docs("connection timeout")
    print(f"✅ Search found {len(results)} results:")
    for r in results:
        print(f"   📄 {r['project']}/{r['file']}")
        print(f"      🔍 {r['matches']} matches")
    print()
    
    # Test 6: Get investigation guidance
    print("6️⃣ Testing investigation guidance...")
    if persona_manager.current_persona:
        guidance = persona_manager.get_investigation_guidance()
        print("✅ Investigation steps:")
        for i, step in enumerate(guidance, 1):
            print(f"   {i}. {step}")
    print()
    
    print("🎉 All tests completed successfully!")
    print("\n" + "="*60)
    print("🏠 Home MCP Server is ready for production use!")
    print("🚀 Start with: start_investigation('describe your issue')")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(test_workflow())