"""
Airflow debugging and monitoring tools
"""
import json
from typing import Optional, Dict, Any, Annotated
from datetime import datetime, timedelta
from mcp.server.fastmcp import FastMCP
from pydantic import Field

# This would be imported from the main server, but for demo purposes:
# from ...server import mcp

# For now, we'll create tools that can be registered
# In a real implementation, these would be imported into the main server

async def get_airflow_dag_status(
    dag_id: Annotated[str, Field(description="Airflow DAG ID to check")],
    environment: Annotated[str, Field(description="Environment (prod/staging)")] = "prod"
) -> str:
    """Check the status of an Airflow DAG"""
    # In a real implementation, this would connect to Airflow API
    # For demo purposes, returning mock data
    
    mock_status = {
        "dag_id": dag_id,
        "environment": environment,
        "state": "running" if dag_id != "failed_dag" else "failed",
        "last_run": "2024-01-06T10:30:00Z",
        "next_run": "2024-01-06T12:30:00Z",
        "failed_tasks": ["extract_user_data"] if dag_id == "failed_dag" else [],
        "success_rate": "95%" if dag_id != "failed_dag" else "60%"
    }
    
    response = f"🔄 **DAG Status**: {dag_id} ({environment})\n\n"
    response += f"**State**: {mock_status['state'].upper()}\n"
    response += f"**Last Run**: {mock_status['last_run']}\n"
    response += f"**Next Run**: {mock_status['next_run']}\n"
    response += f"**Success Rate**: {mock_status['success_rate']}\n"
    
    if mock_status['failed_tasks']:
        response += f"**Failed Tasks**: {', '.join(mock_status['failed_tasks'])}\n"
        response += "\n💡 Use `get_airflow_task_logs()` to investigate failed tasks."
    
    return response


async def get_airflow_task_logs(
    dag_id: Annotated[str, Field(description="Airflow DAG ID")],
    task_id: Annotated[str, Field(description="Task ID within the DAG")],
    execution_date: Annotated[str, Field(description="Execution date (YYYY-MM-DD)")] = None,
    environment: Annotated[str, Field(description="Environment (prod/staging)")] = "prod"
) -> str:
    """Get logs for a specific Airflow task"""
    # Mock implementation
    if not execution_date:
        execution_date = datetime.now().strftime("%Y-%m-%d")
    
    # Simulate different error patterns
    if task_id == "extract_user_data":
        error_log = """
[2024-01-06 10:30:15] INFO - Starting task
[2024-01-06 10:30:20] INFO - Connecting to user service API
[2024-01-06 10:30:25] ERROR - Connection timeout to user-service.prod:8080
[2024-01-06 10:30:25] ERROR - Failed to extract user data: HTTPConnectionPool(host='user-service.prod', port=8080): Max retries exceeded
[2024-01-06 10:30:25] INFO - Task failed with exit code 1
        """
    else:
        error_log = "[2024-01-06 10:30:15] INFO - Task completed successfully"
    
    response = f"📋 **Task Logs**: {dag_id}.{task_id} ({execution_date})\n\n"
    response += f"**Environment**: {environment}\n\n"
    response += "```\n" + error_log.strip() + "\n```\n\n"
    
    if "ERROR" in error_log:
        response += "⚠️ **Issue Detected**: Connection timeout to user service\n"
        response += "💡 **Next Steps**: Check user service health with `get_service_status('user_service')`"
    
    return response


async def check_data_freshness(
    table_name: Annotated[str, Field(description="Database table to check")],
    environment: Annotated[str, Field(description="Environment (prod/staging)")] = "prod"
) -> str:
    """Check data freshness for a specific table"""
    # Mock implementation
    from datetime import datetime, timedelta
    
    # Simulate different freshness scenarios
    if table_name == "user_events":
        last_update = datetime.now() - timedelta(hours=3)
        expected_frequency = "hourly"
        status = "stale"
    else:
        last_update = datetime.now() - timedelta(minutes=15)
        expected_frequency = "15 minutes"
        status = "fresh"
    
    response = f"🕒 **Data Freshness**: {table_name} ({environment})\n\n"
    response += f"**Last Update**: {last_update.strftime('%Y-%m-%d %H:%M:%S')}\n"
    response += f"**Expected Frequency**: {expected_frequency}\n"
    response += f"**Status**: {status.upper()}\n"
    
    if status == "stale":
        response += f"\n⚠️ **Data is stale!** Last update was {int((datetime.now() - last_update).total_seconds() / 3600)} hours ago\n"
        response += "💡 **Investigation**: Check upstream DAG status and API health"
    
    return response


# Tool registration would happen in __init__.py or be imported by main server
TOOLS = [
    get_airflow_dag_status,
    get_airflow_task_logs,
    check_data_freshness
]