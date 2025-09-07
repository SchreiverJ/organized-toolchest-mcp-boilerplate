"""
User Service API monitoring and debugging tools
"""
import json
from typing import Optional, Dict, Any, List, Annotated
from datetime import datetime, timedelta
from pydantic import Field

async def get_service_health(
    service_name: Annotated[str, Field(description="Service name to check")] = "user_service",
    environment: Annotated[str, Field(description="Environment (prod/staging)")] = "prod"
) -> str:
    """Check health status of a service"""
    # Mock implementation - would connect to service health endpoint
    
    # Simulate different health scenarios
    if service_name == "user_service" and environment == "prod":
        health_data = {
            "status": "degraded",
            "response_time": "850ms",
            "error_rate": "3.2%",
            "uptime": "99.8%",
            "active_connections": 245,
            "cpu_usage": "78%",
            "memory_usage": "82%",
            "database_status": "healthy",
            "recent_errors": [
                "Connection timeout to auth-service",
                "Database connection pool exhausted"
            ]
        }
    else:
        health_data = {
            "status": "healthy",
            "response_time": "120ms",
            "error_rate": "0.1%", 
            "uptime": "99.9%",
            "active_connections": 89,
            "cpu_usage": "34%",
            "memory_usage": "45%",
            "database_status": "healthy",
            "recent_errors": []
        }
    
    status_emoji = {"healthy": "✅", "degraded": "⚠️", "down": "❌"}.get(health_data["status"], "❓")
    
    response = f"{status_emoji} **Service Health**: {service_name} ({environment})\n\n"
    response += f"**Status**: {health_data['status'].upper()}\n"
    response += f"**Response Time**: {health_data['response_time']}\n"
    response += f"**Error Rate**: {health_data['error_rate']}\n"
    response += f"**Uptime**: {health_data['uptime']}\n"
    response += f"**Active Connections**: {health_data['active_connections']}\n"
    response += f"**Resource Usage**: CPU {health_data['cpu_usage']}, Memory {health_data['memory_usage']}\n"
    response += f"**Database**: {health_data['database_status']}\n"
    
    if health_data["recent_errors"]:
        response += f"\n⚠️ **Recent Errors**:\n"
        for error in health_data["recent_errors"]:
            response += f"   • {error}\n"
        response += "\n💡 Use `get_service_logs()` for detailed error investigation"
    
    return response


async def get_api_metrics(
    endpoint: Annotated[str, Field(description="API endpoint to check (e.g., '/auth/login')")],
    time_range: Annotated[str, Field(description="Time range (1h, 4h, 24h)")] = "1h",
    environment: Annotated[str, Field(description="Environment (prod/staging)")] = "prod"
) -> str:
    """Get metrics for a specific API endpoint"""
    # Mock implementation
    
    # Simulate different endpoint scenarios
    if endpoint == "/auth/login":
        metrics = {
            "total_requests": 2847,
            "success_rate": "96.8%",
            "avg_response_time": "245ms",
            "p95_response_time": "850ms",
            "error_breakdown": {
                "401 Unauthorized": 67,
                "500 Internal Server Error": 24,
                "503 Service Unavailable": 12
            },
            "peak_rps": 12.4
        }
    else:
        metrics = {
            "total_requests": 1240,
            "success_rate": "99.2%",
            "avg_response_time": "145ms", 
            "p95_response_time": "320ms",
            "error_breakdown": {
                "404 Not Found": 8,
                "500 Internal Server Error": 2
            },
            "peak_rps": 4.2
        }
    
    response = f"📊 **API Metrics**: {endpoint} ({time_range}, {environment})\n\n"
    response += f"**Total Requests**: {metrics['total_requests']:,}\n"
    response += f"**Success Rate**: {metrics['success_rate']}\n"
    response += f"**Avg Response Time**: {metrics['avg_response_time']}\n"
    response += f"**P95 Response Time**: {metrics['p95_response_time']}\n"
    response += f"**Peak RPS**: {metrics['peak_rps']}\n"
    
    if metrics["error_breakdown"]:
        response += f"\n**Error Breakdown**:\n"
        for error_type, count in metrics["error_breakdown"].items():
            response += f"   • {error_type}: {count}\n"
    
    # Alert on high error rates
    success_rate = float(metrics["success_rate"].rstrip('%'))
    if success_rate < 98:
        response += f"\n⚠️ **Alert**: Success rate below 98% ({metrics['success_rate']})\n"
        response += "💡 **Investigation**: Check recent deployments and service dependencies"
    
    return response


async def check_auth_failures(
    time_range: Annotated[str, Field(description="Time range to check (1h, 4h, 24h)")] = "1h",
    environment: Annotated[str, Field(description="Environment (prod/staging)")] = "prod"
) -> str:
    """Check authentication failure patterns"""
    # Mock implementation
    
    auth_data = {
        "total_auth_attempts": 3241,
        "failed_attempts": 198,
        "failure_rate": "6.1%",
        "failure_patterns": {
            "Invalid credentials": 134,
            "Account locked": 42,
            "Token expired": 22
        },
        "suspicious_ips": [
            {"ip": "192.168.1.100", "attempts": 45, "success_rate": "2%"},
            {"ip": "10.0.0.15", "attempts": 23, "success_rate": "8%"}
        ]
    }
    
    response = f"🔐 **Authentication Analysis** ({time_range}, {environment})\n\n"
    response += f"**Total Attempts**: {auth_data['total_auth_attempts']:,}\n"
    response += f"**Failed Attempts**: {auth_data['failed_attempts']:,}\n"
    response += f"**Failure Rate**: {auth_data['failure_rate']}\n"
    
    response += f"\n**Failure Patterns**:\n"
    for pattern, count in auth_data["failure_patterns"].items():
        response += f"   • {pattern}: {count}\n"
    
    if auth_data["suspicious_ips"]:
        response += f"\n🚨 **Suspicious IP Addresses**:\n"
        for ip_data in auth_data["suspicious_ips"]:
            response += f"   • {ip_data['ip']}: {ip_data['attempts']} attempts ({ip_data['success_rate']} success)\n"
        response += "\n💡 **Action**: Consider rate limiting or blocking suspicious IPs"
    
    return response


# Export tools for registration
TOOLS = [
    get_service_health,
    get_api_metrics, 
    check_auth_failures
]