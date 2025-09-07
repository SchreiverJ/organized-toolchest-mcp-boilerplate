"""
Home MCP Server - Multi-Project Investigation Platform

A persona-driven MCP server for development teams managing multiple interconnected projects.
Provides specialized investigation tools and expert guidance for debugging across project boundaries.
"""

import logging
from typing import Any, Dict, Optional, Annotated, List

from mcp.server.fastmcp import FastMCP
from pydantic import Field

from .core.registry import ToolRegistry
from .core.personas import PersonaManager
from .core.doc_manager import DocumentationManager

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("home-mcp-server")

# Initialize core managers
registry = ToolRegistry()
persona_manager = PersonaManager()
doc_manager = DocumentationManager()


# Core Navigation Tools
# Smart Investigation Kickoff Tools
@mcp.tool()
async def start_investigation(
    issue_description: Annotated[str, Field(description="Describe the issue you're investigating (e.g., 'users can't log in', 'data pipeline failed', 'API is slow')")]
) -> str:
    """🔍 Start an investigation by automatically selecting the right persona and tools.
    
    This is your starting point for any investigation. Describe the symptoms and I'll:
    1. Choose the best investigation persona for this type of issue
    2. Load relevant tools and documentation
    3. Provide step-by-step investigation guidance
    4. Begin the debugging process
    
    Examples:
    - "Users are reporting login failures"
    - "Dashboard shows stale data from yesterday" 
    - "API response times are very slow"
    - "Airflow DAG keeps failing"
    """
    issue_lower = issue_description.lower()
    
    # Smart persona selection based on issue description
    selected_persona = None
    if any(word in issue_lower for word in ["data", "pipeline", "etl", "airflow", "stale", "dag"]):
        selected_persona = "data_pipeline_engineer"
    elif any(word in issue_lower for word in ["login", "auth", "user", "api", "service", "timeout"]):
        selected_persona = "user_service_sre"
    else:
        selected_persona = "full_stack_investigator"
    
    # Adopt the persona
    persona_result = await adopt_persona(selected_persona)
    
    # Get investigation guidance
    guidance = await get_investigation_guidance("general")
    
    # Sync documentation
    docs_result = await sync_persona_docs()
    
    response = f"🚀 **Investigation Started**\n\n"
    response += f"**Issue**: {issue_description}\n\n"
    response += f"**Selected Approach**: {selected_persona.replace('_', ' ').title()}\n\n"
    response += f"---\n\n{persona_result}\n\n"
    response += f"---\n\n{guidance}\n\n"
    response += f"---\n\n{docs_result}\n\n"
    response += "**Ready to investigate!** What specific symptoms are you seeing?"
    
    return response


@mcp.tool()
async def investigate_project(
    project_name: Annotated[str, Field(description="Name of the project to investigate")],
    issue_type: Annotated[str, Field(description="Type of issue (e.g., 'service_down', 'data_quality', 'performance')")] = "general"
) -> str:
    """🎯 Start investigating a specific project by loading its tools and selecting the right persona.
    
    Use this when you know which project is having issues. I'll:
    1. Find the best persona for this project
    2. Load project-specific tools
    3. Sync the latest documentation
    4. Provide investigation steps
    
    Examples:
    - investigate_project("user_service", "authentication_failure")
    - investigate_project("data_pipeline", "etl_failure")
    """
    # Find personas that cover this project
    available_personas = persona_manager.get_available_personas()
    best_persona = None
    
    for persona in available_personas:
        persona_info = persona_manager.personas.get(persona["id"], {})
        if project_name in persona_info.get("projects", []):
            best_persona = persona["id"]
            break
    
    if not best_persona:
        best_persona = "full_stack_investigator"
    
    # Adopt persona and start investigation
    persona_result = await adopt_persona(best_persona)
    guidance = await get_investigation_guidance(issue_type)
    docs_result = await sync_persona_docs()
    
    # Get project-specific info
    projects = await get_projects()
    
    response = f"🎯 **Project Investigation Started**\n\n"
    response += f"**Project**: {project_name}\n"
    response += f"**Issue Type**: {issue_type}\n\n"
    response += f"---\n\n{persona_result}\n\n"
    response += f"---\n\n{guidance}\n\n"
    response += f"---\n\n{docs_result}\n\n"
    response += "**Next**: Use the investigation tools to check project health and gather more details."
    
    return response


@mcp.tool()
async def get_available_personas() -> str:
    """📋 List all available investigation personas with their expertise areas.
    
    Use this to see what types of investigation specialists are available.
    Each persona has different tools and investigation approaches.
    """
    personas = persona_manager.get_available_personas()
    
    if not personas:
        return "❌ No investigation personas configured."
    
    response = "🎭 **Available Investigation Personas**:\n\n"
    
    for persona in personas:
        response += f"**{persona['id']}**\n"
        response += f"   👤 {persona['name']}\n"
        response += f"   🧠 Expertise: {persona['expertise']}\n"
        response += f"   🏗️ Projects: {persona['projects']}\n\n"
    
    response += "💡 **Quick Start**: Use `start_investigation()` to automatically select the best persona, "
    response += "or `adopt_persona()` to manually choose one."
    
    return response


@mcp.tool()
async def adopt_persona(
    persona_id: Annotated[str, Field(description="Persona ID to adopt: 'data_pipeline_engineer', 'user_service_sre', or 'full_stack_investigator'")]
) -> str:
    """🎭 Transform into a specialized investigator with relevant tools and expertise.
    
    Available personas:
    - data_pipeline_engineer: Airflow, ETL, data quality debugging
    - user_service_sre: Authentication, APIs, service reliability  
    - full_stack_investigator: Cross-system debugging, root cause analysis
    
    This loads persona-specific tools and provides investigation guidance.
    Use start_investigation() instead for automatic persona selection.
    """
    try:
        result = persona_manager.adopt_persona(persona_id)
        
        # Load tools for this persona's projects
        tools_loaded = []
        for project in result["projects"]:
            try:
                loaded = registry.load_project_tools(project, mcp)
                tools_loaded.extend(loaded)
            except Exception as e:
                logger.warning(f"Could not load tools for project {project}: {e}")
        
        response = f"🎭 I'm now acting as **{result['name']}**\n\n"
        response += f"**Expertise**: {result['expertise']}\n\n"
        response += f"**Focus Projects**: {', '.join(result['projects'])}\n\n"
        response += f"**Tools Loaded**: {len(tools_loaded)} tool modules\n\n"
        response += f"**Investigation Approach**: {result['personality']}\n\n"
        response += "Use `get_investigation_guidance()` for step-by-step debugging approach."
        
        return response
        
    except Exception as e:
        return f"❌ Failed to adopt persona: {str(e)}"


@mcp.tool()
async def get_investigation_guidance(
    issue_type: Annotated[str, Field(description="Type of issue to investigate")] = "general"
) -> str:
    """Get persona-specific investigation steps for debugging"""
    current_persona = persona_manager.get_current_persona()
    if not current_persona:
        return "❌ No persona adopted. Use `adopt_persona()` first to get specialized guidance."
    
    patterns = persona_manager.get_investigation_guidance(issue_type)
    
    response = f"🔍 **Investigation Steps** ({current_persona['name']}):\n\n"
    for i, step in enumerate(patterns, 1):
        response += f"{i}. {step}\n"
    
    return response


@mcp.tool()
async def sync_persona_docs() -> str:
    """Update documentation for all projects in current persona's scope"""
    current_persona = persona_manager.get_current_persona()
    if not current_persona:
        return "❌ No persona adopted. Use `adopt_persona()` first."
    
    projects = persona_manager.get_persona_projects()
    results = doc_manager.sync_persona_docs(projects)
    
    response = "📚 **Documentation Sync Results**:\n\n"
    for project, result in results.items():
        status_emoji = {"success": "✅", "error": "❌", "warning": "⚠️", "skipped": "⏭️"}.get(result["status"], "❓")
        response += f"{status_emoji} **{project}**: {result.get('message', result['status'])}\n"
        
        if result.get('files_count'):
            response += f"   📄 {result['files_count']} documentation files available\n"
    
    return response


@mcp.tool()
async def search_docs(
    query: Annotated[str, Field(description="Search query for documentation")],
    project: Annotated[Optional[str], Field(description="Specific project to search in")] = None
) -> str:
    """Search documentation using text matching"""
    results = doc_manager.search_docs(query, project)
    
    if not results:
        return f"📄 No documentation found matching '{query}'"
    
    response = f"📄 **Documentation Search Results** for '{query}':\n\n"
    
    for result in results[:5]:  # Limit to top 5 results
        response += f"**📁 {result['project']}** - {result['file']}\n"
        response += f"```\n{result['excerpt']}\n```\n\n"
    
    if len(results) > 5:
        response += f"... and {len(results) - 5} more results\n"
    
    return response


@mcp.tool()
async def get_projects() -> str:
    """List all registered projects with their information"""
    projects = registry.get_projects()
    
    if not projects:
        return "📂 No projects registered yet. Add projects to the `projects/` directory."
    
    response = "📂 **Registered Projects**:\n\n"
    for project in projects:
        response += f"**{project['name']}**\n"
        response += f"   📝 {project['description']}\n"
        response += f"   🏷️ Tags: {', '.join(project['tags'])}\n"
        response += f"   🔧 Tools: {project['tool_count']} modules\n\n"
    
    return response


@mcp.tool()
async def search_projects(
    query: Annotated[str, Field(description="Search query for projects")]
) -> str:
    """Search projects by name, description, or tags"""
    results = registry.search_projects(query)
    
    if not results:
        return f"🔍 No projects found matching '{query}'"
    
    response = f"🔍 **Project Search Results** for '{query}':\n\n"
    for result in results:
        response += f"**{result['name']}**\n"
        response += f"   📝 {result['description']}\n"
        response += f"   🏷️ Tags: {', '.join(result['tags'])}\n\n"
    
    return response


def main():
    """Main entry point for the MCP server"""
    mcp.run(transport='stdio')


if __name__ == "__main__":
    main()