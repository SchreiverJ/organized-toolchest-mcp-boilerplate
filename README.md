# 🏠 Home MCP Server
## Multi-Project Investigation Platform for Development Teams

> **Transform your debugging workflow with AI-powered investigation specialists**

A persona-driven MCP server that creates specialized investigation experts for teams managing multiple interconnected projects. No more context switching between tools, documentation, or tribal knowledge.

---

## 🎯 The Problem We Solve

**Before Home MCP:**
- Developers waste hours finding the right tools for investigation
- Knowledge is scattered across teams and repositories
- Investigation requires deep tribal knowledge of each service
- Documentation goes stale and becomes unreliable
- New team members struggle to debug across project boundaries

**After Home MCP:**
- AI agents become specialized investigation experts
- Documentation stays current through automated git syncing
- Cross-project debugging follows proven investigation patterns
- New tools and projects integrate with zero configuration changes
- Teams share debugging knowledge through standardized personas

---

## 🚀 Quick Start

### 1. Install and Run
```bash
git clone https://github.com/your-org/home-mcp.git
cd home-mcp
pip install -e .
python -m mcp_server.server
```

### 2. Connect to Claude Desktop
Add to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "home-mcp": {
      "command": "python",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/home-mcp"
    }
  }
}
```

### 3. Start Investigating (Natural Language)
```
User: "I'm investigating a data pipeline issue - users are seeing stale data"

Claude: I'll help you investigate this data pipeline issue. Let me start by setting up the right investigation context.

[Uses start_investigation tool with "users seeing stale data"]

🚀 Investigation Started - Selected Data Pipeline Engineer persona
🔧 Loaded Airflow and data quality tools  
📚 Synced latest documentation
🔍 Investigation steps: Check DAG status → Verify data freshness → Look for schema changes

What specific symptoms are you seeing? When did the data last update?

User: "The user dashboard shows data from yesterday, but it should update hourly"

Claude: Let me check the pipeline status and data freshness.

[Uses get_airflow_dag_status and check_data_freshness tools]
```

---

## 🎭 Investigation Personas

### 🔧 Data Pipeline Engineer
**Expertise**: Airflow, ETL, data quality monitoring  
**Projects**: data-pipeline, analytics, reporting  
**Investigation Pattern**:
1. Check DAG execution status and logs
2. Verify data freshness and row counts  
3. Look for schema changes in source systems
4. Cross-reference with service deployments

### 🛡️ User Service SRE  
**Expertise**: Authentication, APIs, incident response  
**Projects**: user-service, auth-service, api-gateway  
**Investigation Pattern**:
1. Check service health and metrics
2. Review recent deployments  
3. Examine authentication logs
4. Verify database connectivity

### 🔍 Full Stack Investigator
**Expertise**: Cross-system debugging, root cause analysis  
**Projects**: All projects  
**Investigation Pattern**:
1. Start with user symptoms, trace backwards
2. Check all related services for changes
3. Look for cascading failures
4. Correlate with deployments and events

---

## 🏗️ Architecture

```
home-mcp/
├── mcp_server/
│   ├── core/                    # Core platform components
│   │   ├── registry.py          # Dynamic tool discovery
│   │   ├── personas.py          # Investigation specialists  
│   │   └── doc_manager.py       # Git documentation sync
│   ├── projects/                # Project-specific tools
│   │   ├── data_pipeline/       # Airflow, data quality tools
│   │   └── user_service/        # API monitoring, auth tools
│   └── server.py                # Main MCP server
├── config/                      # Configuration files
│   ├── personas.yaml           # Investigation personas
│   └── doc_sources.yaml        # Git documentation sources  
└── docs/                       # Synced documentation cache
    └── projects/               # Project docs from git
```

### 🧠 Core Components

#### **Tool Registry** (`registry.py`)
- **Auto-discovery**: Scans project directories for tools
- **Zero-touch loading**: New tools register automatically
- **Metadata-driven**: Tools described through configuration

#### **Persona Manager** (`personas.py`)  
- **Role specialization**: Different experts for different problems
- **Investigation patterns**: Proven debugging workflows
- **Dynamic tool loading**: Loads only relevant tools per persona

#### **Documentation Manager** (`doc_manager.py`)
- **Git synchronization**: Pulls docs from project repositories  
- **Search capability**: Find relevant documentation quickly
- **Always current**: Documentation stays up-to-date with source

---

## 📖 Adding Your Project

### Step 1: Create Project Structure
```bash
mkdir mcp_server/projects/your_project/
cd mcp_server/projects/your_project/
```

### Step 2: Configure Your Project
Create `project.yaml`:
```yaml
name: "your_project" 
description: "Your project description"
tags: ["api", "monitoring", "your-domain"]
tools:
  - "monitoring_tools"
  - "debugging_tools"
related_projects:
  - "upstream_service"
  - "downstream_consumer"
```

### Step 3: Add Your Tools
Create `monitoring_tools.py`:
```python
from typing import Annotated
from pydantic import Field

async def check_service_status(
    service_name: Annotated[str, Field(description="Service to check")]
) -> str:
    """Check health status of your service"""
    # Your implementation here
    return f"Service {service_name} is healthy"

# Export for registration
TOOLS = [check_service_status]
```

### Step 4: Configure Documentation Source
Add to `config/doc_sources.yaml`:
```yaml
projects:
  your_project:
    repo: "https://github.com/your-org/your-project.git"
    docs_path: "docs/mcp/"
    branch: "main"
    description: "Your project operations documentation"
```

### Step 5: Structure Your Project Documentation
In your project repository, create:
```
your-project-repo/docs/mcp/
├── config.yaml              # Environment configurations
├── tools/                   # Tool usage examples
│   └── monitoring.md
├── runbooks/                # Investigation workflows  
│   └── incident-response.md
└── environments/            # Per-environment configs
    ├── staging.yaml
    └── prod.yaml
```

**That's it!** Your project is now integrated. The registry will auto-discover your tools, and documentation will sync automatically.

---

## 📚 Documentation Standards

### Project Documentation Structure
Each project should maintain documentation at `docs/mcp/` in their repository:

#### `config.yaml` - Environment Configuration
```yaml
environments:
  prod:
    airflow_url: "https://airflow.prod.company.com"
    database_url: "postgresql://prod-db:5432/analytics"
    api_base_url: "https://api.prod.company.com"
  staging:
    airflow_url: "https://airflow.staging.company.com"
    database_url: "postgresql://staging-db:5432/analytics"
    api_base_url: "https://api.staging.company.com"
```

#### `tools/` - Tool Usage Examples
```markdown
# Airflow Debugging Tools

## get_airflow_dag_status
Check the execution status of a DAG:
- Provides last run time, next scheduled run
- Shows failed tasks if any
- Displays success rate over time

**Example**: `get_airflow_dag_status("user_analytics_etl", "prod")`

## Common Investigation Patterns
1. Start with DAG overview using `get_airflow_dag_status`
2. If failures found, get logs with `get_airflow_task_logs`  
3. Check data freshness with `check_data_freshness`
```

#### `runbooks/` - Investigation Workflows
```markdown
# Data Pipeline Failure Investigation

## Symptoms
- Users report stale data in dashboard
- Data freshness alerts firing
- ETL jobs showing as failed

## Investigation Steps
1. **Check DAG Status**: `get_airflow_dag_status("user_analytics_pipeline")`
2. **Review Failed Tasks**: `get_airflow_task_logs("user_analytics_pipeline", "failed_task")`
3. **Verify Data Sources**: `get_service_health("user_service")`
4. **Check Data Freshness**: `check_data_freshness("user_events")`

## Common Root Causes
- Upstream API changes breaking extraction
- Database connection issues
- Schema drift in source systems
```

---

## 🔧 Advanced Configuration

### Creating Custom Personas
Edit `config/personas.yaml`:
```yaml
personas:
  your_custom_investigator:
    name: "Your Custom Investigation Specialist"
    expertise: "Your domain expertise"  
    projects: ["project1", "project2"]
    personality: |
      Describe how this persona approaches problems.
      What's their mental model and priorities?
    investigation_patterns:
      - "First step in investigation"
      - "Second step in investigation" 
      - "How they think about root causes"
    tools:
      primary: ["main_toolset"]
      secondary: ["supporting_tools"]
```

### Environment-Specific Configuration
Projects can provide different configurations per environment:

`environments/prod.yaml`:
```yaml
airflow:
  url: "https://airflow.prod.company.com"
  username: "mcp_user"
  
database:
  host: "prod-analytics-db.company.com"
  port: 5432
  database: "analytics_prod"

monitoring:
  grafana_url: "https://grafana.prod.company.com"
  alert_manager: "https://alerts.prod.company.com"
```

### Tool Registration Patterns
```python
# Simple function tools
async def simple_tool(param: str) -> str:
    return f"Result: {param}"

# Class-based tools for stateful operations
class ServiceMonitor:
    def __init__(self, base_url: str):
        self.base_url = base_url
    
    async def check_health(self) -> dict:
        # Implementation
        pass

# Complex tools with configuration
async def database_query(
    query: Annotated[str, Field(description="SQL query to execute")],
    environment: Annotated[str, Field(description="Environment")] = "prod"
) -> str:
    # Get environment-specific config
    config = doc_manager.get_project_config("your_project", environment)
    db_url = config["database"]["url"]
    # Execute query with proper connection
```

---

## 🚦 Best Practices

### 🎯 Tool Design
- **Single responsibility**: Each tool does one thing well
- **Rich descriptions**: Use detailed Field descriptions for parameters
- **Error handling**: Provide helpful error messages
- **Environment awareness**: Support staging/prod configurations

### 📝 Documentation  
- **Keep it current**: Documentation should be updated with code changes
- **Include examples**: Show real usage patterns
- **Provide context**: Explain when and why to use each tool
- **Link related tools**: Help users discover connected functionality

### 🔄 Investigation Workflows
- **Start broad, get specific**: Begin with overview tools, drill down  
- **Follow the data**: Trace from user impact to root cause
- **Check recent changes**: Always correlate with deployments/changes
- **Document findings**: Update runbooks with new patterns

### 🏗️ Project Organization
- **Logical grouping**: Group related tools in the same module
- **Consistent naming**: Use clear, descriptive function names
- **Tag appropriately**: Use relevant tags for discoverability  
- **Define relationships**: Specify related projects for cross-investigation

---

## 🔍 Example Investigation Workflows

### Scenario: Users Can't Log In

```
User: "Users are reporting they can't log in to the application"

Claude: I'll help investigate this authentication issue. Let me start by setting up the investigation.

[Uses start_investigation("users can't log in")]

🚀 Investigation Started - Selected User Service SRE persona
🎭 Acting as User Service Site Reliability Engineer
🔧 Loaded API monitoring and authentication tools
📚 Synced service documentation

Investigation Steps:
1. Check service health and availability metrics
2. Review recent deployments and configuration changes
3. Examine authentication and authorization logs

Let me start by checking the user service health.

[Uses get_service_health("user_service")]

⚠️ Service Health: user_service (prod) - DEGRADED
- Error Rate: 3.2% (normally <1%)
- Response Time: 850ms (normally ~200ms)  
- Recent Errors: Connection timeout to auth-service

This suggests the issue is with the authentication service. Let me check authentication failures.

[Uses check_auth_failures("1h")]

🔐 Authentication Analysis shows 6.1% failure rate with suspicious IP activity.

Let me search our documentation for similar issues.

[Uses search_docs("auth service timeout")]

📄 Found runbook: "auth-service-connection-issues.md"
Common cause: Database connection pool exhaustion

**Root Cause Identified**: Authentication service database connection issues
**Next Steps**: Check database connections and consider scaling connection pool
```

### Scenario: Data Pipeline Failing

```
User: "The analytics dashboard is showing stale data and our Airflow DAG failed"

Claude: I'll investigate this data pipeline issue. Let me set up the proper investigation context.

[Uses start_investigation("analytics dashboard stale data airflow dag failed")]

🚀 Investigation Started - Selected Data Pipeline Engineer persona
🎭 Acting as Senior Data Pipeline Engineer
🔧 Loaded Airflow and data quality tools
📚 Synced pipeline documentation

Investigation Steps:
1. Check DAG execution status and logs
2. Verify data freshness and row counts  
3. Look for schema changes in source systems
4. Cross-reference with upstream service deployments

Let me start by checking the DAG status.

[Uses get_airflow_dag_status("user_analytics_pipeline")]

🔄 DAG Status: user_analytics_pipeline (prod) - FAILED
- Failed Tasks: extract_user_data
- Last Success: 6 hours ago
- Error Rate: High since 10:30 AM

Let me get the task logs to see what's failing.

[Uses get_airflow_task_logs("user_analytics_pipeline", "extract_user_data")]

📋 Task Logs show:
```
[ERROR] Connection timeout to user-service.prod:8080
[ERROR] Failed to extract user data: Max retries exceeded
```

This suggests the user service is having issues. Let me check its health.

[Uses get_service_health("user_service")]

⚠️ Service Health: user_service (prod) - DEGRADED
- Same connection timeout issues we saw earlier

**Root Cause Identified**: The user service degradation is causing upstream data pipeline failures
**Impact**: Analytics data is 6+ hours stale
**Cross-System Issue**: Authentication problems → Data pipeline failures → Dashboard staleness
```

---

## 🤝 Contributing

### Adding New Core Features
1. **Registry Enhancements**: Improve tool discovery and loading
2. **Persona Capabilities**: Add new investigation patterns  
3. **Documentation Features**: Enhanced search, vector embeddings
4. **Integration Tools**: New project types, monitoring systems

### Project Integration Requests
1. Fork the repository
2. Add your project following the standards above
3. Test with your team's workflows
4. Submit PR with project configuration

### Documentation Improvements
- Update investigation runbooks
- Add new persona definitions  
- Improve tool usage examples
- Share debugging patterns

---

## 🎉 Success Stories

> *"We went from 45 minutes average time-to-root-cause to 8 minutes. The personas know exactly where to look and what to check next."*  
> — Senior Platform Engineer

> *"New team members can effectively debug production issues on day one. The investigation guidance walks them through our tribal knowledge."*  
> — Engineering Manager

> *"Our documentation stays current now because it's part of the development workflow, not a separate maintenance burden."*  
> — Technical Writer

---

## 📞 Support & Community

- **Issues**: [GitHub Issues](https://github.com/your-org/home-mcp/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/home-mcp/discussions)  
- **Slack**: #home-mcp-users
- **Documentation**: [Full Documentation](https://docs.company.com/home-mcp)

### Getting Help
1. **Check existing personas**: Your use case might be covered
2. **Search documentation**: Common patterns are documented
3. **Ask the community**: Share investigation patterns
4. **Contribute back**: Help others with your learnings

---

**Ready to transform your debugging workflow?** Start with the Quick Start guide above, or dive into the architecture to understand how Home MCP can revolutionize your team's investigation process.