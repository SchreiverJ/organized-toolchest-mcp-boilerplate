# Authentication Service Issues

## Common Symptoms
- Users cannot log in
- Authentication failures spike
- API returning 401/403 errors
- Service health shows degraded status

## Investigation Steps

### 1. Check Service Health
Use `get_service_health("user_service")`:
- Response time metrics
- Error rate percentage  
- Active connection counts
- Recent error messages

### 2. Analyze Authentication Patterns
Use `check_auth_failures("1h")`:
- Failure rate trends
- Failed attempt patterns
- Suspicious IP addresses
- Common failure reasons

### 3. Review API Metrics
Use `get_api_metrics("/auth/login", "1h")`:
- Request volume trends
- Success rate over time
- Response time percentiles
- Error distribution

## Common Root Causes

### Database Connection Pool Exhaustion
- **Symptom**: "Connection timeout to auth-service", high response times
- **Investigation**: Check active database connections
- **Solution**: Scale connection pool or restart service

### Rate Limiting Issues
- **Symptom**: Many 429 responses, legitimate users blocked
- **Investigation**: Review rate limiting rules and IP patterns
- **Solution**: Adjust rate limits or whitelist legitimate traffic

### Authentication Token Expiry
- **Symptom**: Sudden spike in 401 errors for existing sessions  
- **Investigation**: Check token validity and refresh mechanisms
- **Solution**: Extend token lifetime or fix refresh logic

### Malicious Activity
- **Symptom**: Unusual failure patterns, suspicious IPs
- **Investigation**: Analyze IP geolocation and attack patterns
- **Solution**: Block malicious IPs, implement CAPTCHA

## Quick Fixes
1. **Service Restart**: Often resolves connection pool issues
2. **Load Balancer Check**: Ensure healthy instances receiving traffic
3. **Database Connectivity**: Verify database is responsive
4. **Recent Deployments**: Check if issue correlates with recent changes