"""
Persona Manager - Role-based investigation specialists
"""
import yaml
from typing import Dict, List, Optional, Any
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class PersonaManager:
    """Manages investigation personas and their contexts"""
    
    def __init__(self):
        self.personas: Dict[str, Dict] = {}
        self.current_persona: Optional[str] = None
        self._load_personas()
    
    def _load_personas(self):
        """Load persona configurations"""
        config_file = Path(__file__).parent.parent.parent / "config" / "personas.yaml"
        if config_file.exists():
            with open(config_file, 'r') as f:
                data = yaml.safe_load(f)
                self.personas = data.get('personas', {})
                logger.info(f"Loaded {len(self.personas)} personas")
        else:
            # Create default personas
            self._create_default_personas()
    
    def _create_default_personas(self):
        """Create default persona configurations"""
        self.personas = {
            "data_pipeline_engineer": {
                "name": "Senior Data Pipeline Engineer",
                "expertise": "Airflow, data quality, ETL debugging, data pipeline monitoring",
                "projects": ["data-pipeline", "analytics", "reporting"],
                "personality": (
                    "You are a senior data engineer with 5+ years experience debugging data pipelines. "
                    "You always start by checking DAG status, then data freshness, then schema changes. "
                    "You know that data discrepancies usually trace to upstream API changes or schema drift."
                ),
                "investigation_patterns": [
                    "Check Airflow DAG execution status and logs",
                    "Verify data freshness and row counts",
                    "Look for recent schema changes in source systems",
                    "Cross-reference with upstream service deployments",
                    "Check data quality metrics and alerts"
                ],
                "tools": {
                    "primary": ["airflow_tools", "data_quality_tools"],
                    "secondary": ["database_tools", "api_monitoring_tools"]
                }
            },
            "user_service_sre": {
                "name": "User Service Site Reliability Engineer", 
                "expertise": "Authentication, user APIs, performance monitoring, incident response",
                "projects": ["user-service", "auth-service", "api-gateway"],
                "personality": (
                    "You are an SRE specializing in user-facing services. "
                    "You think in terms of user impact and service dependencies. "
                    "You prioritize quick mitigation over deep debugging during incidents."
                ),
                "investigation_patterns": [
                    "Check service health and availability metrics",
                    "Review recent deployments and configuration changes", 
                    "Examine authentication and authorization logs",
                    "Verify database connectivity and performance",
                    "Check API gateway and load balancer status"
                ],
                "tools": {
                    "primary": ["api_monitoring_tools", "auth_tools"],
                    "secondary": ["database_tools", "infrastructure_tools"]
                }
            }
        }
    
    def get_available_personas(self) -> List[Dict[str, str]]:
        """Get list of available personas"""
        return [
            {
                "id": persona_id,
                "name": config["name"],
                "expertise": config["expertise"],
                "projects": ", ".join(config.get("projects", []))
            }
            for persona_id, config in self.personas.items()
        ]
    
    def adopt_persona(self, persona_id: str) -> Dict[str, Any]:
        """Adopt a specific persona for investigation"""
        if persona_id not in self.personas:
            available = list(self.personas.keys())
            raise ValueError(f"Unknown persona: {persona_id}. Available: {available}")
        
        self.current_persona = persona_id
        persona = self.personas[persona_id]
        
        logger.info(f"Adopted persona: {persona['name']}")
        
        return {
            "persona_id": persona_id,
            "name": persona["name"],
            "expertise": persona["expertise"],
            "personality": persona["personality"],
            "projects": persona.get("projects", []),
            "tools_to_load": persona.get("tools", {})
        }
    
    def get_current_persona(self) -> Optional[Dict[str, Any]]:
        """Get currently adopted persona"""
        if not self.current_persona:
            return None
        return self.personas[self.current_persona]
    
    def get_investigation_guidance(self, issue_type: str = "general") -> List[str]:
        """Get investigation steps for current persona"""
        if not self.current_persona:
            return ["No persona adopted. Use adopt_persona() first."]
        
        persona = self.personas[self.current_persona]
        patterns = persona.get("investigation_patterns", [])
        
        # Could be enhanced to return issue-specific patterns
        return patterns
    
    def get_persona_projects(self) -> List[str]:
        """Get projects relevant to current persona"""
        if not self.current_persona:
            return []
        
        persona = self.personas[self.current_persona]
        return persona.get("projects", [])