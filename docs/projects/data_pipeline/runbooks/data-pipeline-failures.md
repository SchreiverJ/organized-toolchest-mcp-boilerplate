# Data Pipeline Failure Investigation

## Common Symptoms
- Users report stale data in dashboards
- Data freshness alerts firing
- ETL jobs showing as failed in Airflow
- Analytics queries returning old results

## Investigation Steps

### 1. Check DAG Status
Use `get_airflow_dag_status("pipeline_name")` to check:
- Current DAG state (running/failed/success)  
- Last successful run timestamp
- Failed tasks if any
- Success rate over time

### 2. Review Task Logs
If tasks are failing, use `get_airflow_task_logs("dag_id", "task_id")`:
- Look for connection timeouts
- Check for schema validation errors
- Identify data source issues

### 3. Verify Data Freshness
Use `check_data_freshness("table_name")`:
- Compare last update with expected frequency
- Identify stale tables
- Check row counts and data completeness

### 4. Cross-Reference Service Health
Often data issues trace to upstream services:
- Check API health of data sources
- Verify database connectivity
- Look for recent service deployments

## Common Root Causes

### Connection Timeouts
- **Symptom**: "Connection timeout to service.prod:8080"
- **Investigation**: Check upstream service health
- **Solution**: Retry mechanism or service scaling

### Schema Drift  
- **Symptom**: "Column 'new_field' not found"
- **Investigation**: Compare current vs expected schema
- **Solution**: Update ETL to handle schema changes

### Data Source Unavailable
- **Symptom**: "Failed to connect to database"  
- **Investigation**: Check database status and credentials
- **Solution**: Database restart or credential refresh

## Escalation Path
1. **Immediate**: Check if issue affects user-facing features
2. **Short-term**: Implement workarounds or manual data refresh
3. **Long-term**: Address root cause and improve monitoring