"""
Documentation Manager - Git-based documentation syncing and search
"""
import os
import yaml
import subprocess
import logging
from typing import Dict, List, Optional, Any
from pathlib import Path

logger = logging.getLogger(__name__)

class DocumentationManager:
    """Manages project documentation syncing from git repositories"""
    
    def __init__(self):
        self.doc_sources: Dict[str, Dict] = {}
        self.docs_dir = Path(__file__).parent.parent.parent / "docs"
        self.docs_dir.mkdir(exist_ok=True)
        self._load_doc_sources()
    
    def _load_doc_sources(self):
        """Load documentation source configurations"""
        config_file = Path(__file__).parent.parent.parent / "config" / "doc_sources.yaml"
        if config_file.exists():
            with open(config_file, 'r') as f:
                data = yaml.safe_load(f)
                self.doc_sources = data.get('projects', {})
        else:
            self._create_default_doc_sources()
    
    def _create_default_doc_sources(self):
        """Create example documentation sources"""
        self.doc_sources = {
            "data_pipeline": {
                "repo": "https://github.com/example/data-pipeline.git",
                "docs_path": "docs/mcp/",
                "branch": "main",
                "description": "Data pipeline operations documentation"
            },
            "user_service": {
                "repo": "https://github.com/example/user-service.git", 
                "docs_path": "docs/operations/",
                "branch": "main",
                "description": "User service monitoring and troubleshooting"
            }
        }
    
    def sync_project_docs(self, project_name: str) -> Dict[str, Any]:
        """Sync documentation for a specific project"""
        if project_name not in self.doc_sources:
            raise ValueError(f"No documentation source configured for project: {project_name}")
        
        source = self.doc_sources[project_name]
        project_docs_dir = self.docs_dir / "projects" / project_name
        
        try:
            # Clone or pull the repository
            if project_docs_dir.exists():
                result = self._git_pull(project_docs_dir)
                action = "Updated"
            else:
                project_docs_dir.parent.mkdir(exist_ok=True)
                result = self._git_clone(source["repo"], project_docs_dir, source["branch"])
                action = "Cloned"
            
            # Check if docs path exists
            docs_path = project_docs_dir / source["docs_path"]
            if not docs_path.exists():
                logger.warning(f"Documentation path not found: {docs_path}")
                return {
                    "project": project_name,
                    "status": "warning",
                    "message": f"Documentation path '{source['docs_path']}' not found in repository",
                    "docs_available": False
                }
            
            # Count documentation files
            doc_files = list(docs_path.rglob("*.md")) + list(docs_path.rglob("*.yaml"))
            
            logger.info(f"{action} documentation for {project_name}: {len(doc_files)} files")
            
            return {
                "project": project_name,
                "status": "success",
                "action": action.lower(),
                "files_count": len(doc_files),
                "docs_path": str(docs_path),
                "docs_available": True
            }
            
        except Exception as e:
            logger.error(f"Failed to sync docs for {project_name}: {e}")
            return {
                "project": project_name,
                "status": "error",
                "message": str(e),
                "docs_available": False
            }
    
    def _git_clone(self, repo_url: str, target_dir: Path, branch: str = "main") -> str:
        """Clone a git repository"""
        cmd = ["git", "clone", "-b", branch, "--depth", "1", repo_url, str(target_dir)]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout
    
    def _git_pull(self, repo_dir: Path) -> str:
        """Pull latest changes from git repository"""
        cmd = ["git", "-C", str(repo_dir), "pull", "--ff-only"]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout
    
    def sync_persona_docs(self, persona_projects: List[str]) -> Dict[str, Any]:
        """Sync documentation for all projects in a persona's scope"""
        results = {}
        
        for project in persona_projects:
            if project in self.doc_sources:
                results[project] = self.sync_project_docs(project)
            else:
                results[project] = {
                    "project": project,
                    "status": "skipped",
                    "message": "No documentation source configured",
                    "docs_available": False
                }
        
        return results
    
    def search_docs(self, query: str, project: Optional[str] = None) -> List[Dict[str, Any]]:
        """Search documentation files (basic text search for now)"""
        results = []
        search_dirs = []
        
        if project:
            # Search specific project
            project_docs = self.docs_dir / "projects" / project
            if project_docs.exists():
                search_dirs.append(project_docs)
        else:
            # Search all projects
            projects_dir = self.docs_dir / "projects"
            if projects_dir.exists():
                search_dirs.extend([d for d in projects_dir.iterdir() if d.is_dir()])
        
        for docs_dir in search_dirs:
            for doc_file in docs_dir.rglob("*.md"):
                try:
                    content = doc_file.read_text(encoding='utf-8')
                    if query.lower() in content.lower():
                        # Extract relevant excerpt
                        lines = content.split('\n')
                        matching_lines = [i for i, line in enumerate(lines) if query.lower() in line.lower()]
                        
                        if matching_lines:
                            # Get context around first match
                            start = max(0, matching_lines[0] - 2)
                            end = min(len(lines), matching_lines[0] + 3)
                            excerpt = '\n'.join(lines[start:end])
                            
                            results.append({
                                "file": str(doc_file.relative_to(self.docs_dir)),
                                "project": doc_file.parts[-3] if len(doc_file.parts) > 2 else "unknown",
                                "excerpt": excerpt,
                                "matches": len(matching_lines)
                            })
                except Exception as e:
                    logger.warning(f"Error reading {doc_file}: {e}")
        
        # Sort by number of matches
        return sorted(results, key=lambda x: x["matches"], reverse=True)
    
    def get_project_config(self, project_name: str, environment: str = "prod") -> Optional[Dict[str, Any]]:
        """Get configuration for a project from its documentation"""
        project_docs = self.docs_dir / "projects" / project_name
        
        # Look for environment-specific config
        env_config = project_docs / "environments" / f"{environment}.yaml"
        if env_config.exists():
            with open(env_config, 'r') as f:
                return yaml.safe_load(f)
        
        # Look for general config
        general_config = project_docs / "config.yaml"
        if general_config.exists():
            with open(general_config, 'r') as f:
                return yaml.safe_load(f)
        
        return None