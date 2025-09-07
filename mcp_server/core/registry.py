"""
Tool Registry - Dynamic discovery and loading of project tools
"""
import os
import importlib
import yaml
from typing import Dict, List, Optional, Any
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class ToolRegistry:
    """Manages dynamic tool discovery and loading"""
    
    def __init__(self):
        self.registered_projects: Dict[str, Dict] = {}
        self.loaded_tools: Dict[str, Any] = {}
        self._scan_projects()
    
    def _scan_projects(self):
        """Scan for project configurations and register them"""
        projects_dir = Path(__file__).parent.parent / "projects"
        if not projects_dir.exists():
            return
            
        for project_dir in projects_dir.iterdir():
            if project_dir.is_dir() and (project_dir / "__init__.py").exists():
                self._register_project_from_dir(project_dir)
    
    def _register_project_from_dir(self, project_dir: Path):
        """Register a project from its directory structure"""
        project_name = project_dir.name
        
        # Look for project config
        config_file = project_dir / "project.yaml"
        if config_file.exists():
            with open(config_file, 'r') as f:
                config = yaml.safe_load(f)
        else:
            # Default config based on directory structure
            config = {
                "name": project_name,
                "description": f"Tools for {project_name}",
                "tags": [project_name],
                "tools": []
            }
        
        # Scan for tool files
        for py_file in project_dir.glob("*.py"):
            if py_file.name != "__init__.py":
                config["tools"].append(py_file.stem)
        
        self.registered_projects[project_name] = config
        logger.info(f"Registered project: {project_name}")
    
    def get_projects(self) -> List[Dict]:
        """Get list of all registered projects"""
        return [
            {
                "name": name,
                "description": config.get("description", ""),
                "tags": config.get("tags", []),
                "tool_count": len(config.get("tools", []))
            }
            for name, config in self.registered_projects.items()
        ]
    
    def search_projects(self, query: str) -> List[Dict]:
        """Search projects by name, description, or tags"""
        query = query.lower()
        results = []
        
        for name, config in self.registered_projects.items():
            # Search in name, description, and tags
            searchable_text = " ".join([
                name,
                config.get("description", ""),
                " ".join(config.get("tags", []))
            ]).lower()
            
            if query in searchable_text:
                results.append({
                    "name": name,
                    "description": config.get("description", ""),
                    "tags": config.get("tags", []),
                    "relevance": searchable_text.count(query)
                })
        
        # Sort by relevance
        return sorted(results, key=lambda x: x["relevance"], reverse=True)
    
    def load_project_tools(self, project_name: str, mcp_server=None) -> List[str]:
        """Load and register all tools for a specific project"""
        if project_name not in self.registered_projects:
            raise ValueError(f"Unknown project: {project_name}")
        
        config = self.registered_projects[project_name]
        loaded_tools = []
        
        for tool_module in config.get("tools", []):
            try:
                module_path = f"mcp_server.projects.{project_name}.{tool_module}"
                module = importlib.import_module(module_path)
                
                # Get tools from module and register them
                if hasattr(module, 'TOOLS') and mcp_server:
                    for tool_func in module.TOOLS:
                        # Register with MCP server
                        mcp_server.tool()(tool_func)
                        loaded_tools.append(f"{project_name}.{tool_module}.{tool_func.__name__}")
                        logger.info(f"Registered tool: {tool_func.__name__}")
                
                loaded_tools.append(f"{project_name}.{tool_module}")
                logger.info(f"Loaded tool module: {module_path}")
            except ImportError as e:
                logger.error(f"Failed to load tool {module_path}: {e}")
        
        return loaded_tools
    
    def get_project_info(self, project_name: str) -> Optional[Dict]:
        """Get detailed information about a project"""
        return self.registered_projects.get(project_name)