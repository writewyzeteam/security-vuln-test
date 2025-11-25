# Security Guidelines

## Database Security
- All database queries MUST use parameterized statements
- Never use string concatenation or f-strings for SQL queries
- Example: `cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))`

## Credential Management
- No hardcoded credentials in source code
- Use environment variables or secure vaults
- Never commit API keys or passwords

## Input Validation
- All user input must be validated and sanitized
- Use allowlists, not denylists
- Escape special characters appropriately

## Authentication & Authorization
- All admin endpoints require authentication
- Implement role-based access control (RBAC)
- Use Flask-Login or similar framework

## Cryptography
- Use bcrypt or Argon2 for password hashing
- Never use MD5 or SHA1 for passwords
- Use strong encryption algorithms (AES-256)

## OWASP Compliance
This application must follow OWASP Top 10 guidelines:
- Injection prevention
- Broken authentication protection
- Sensitive data exposure prevention
- XML external entities protection
- Broken access control prevention
- Security misconfiguration prevention
- Cross-site scripting (XSS) prevention
- Insecure deserialization prevention
- Using components with known vulnerabilities
- Insufficient logging & monitoring prevention
