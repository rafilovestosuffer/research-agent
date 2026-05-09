# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.x.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability within Finance Tracker, please send an e-mail to the maintainers. All security vulnerabilities will be promptly addressed.

Please include the following:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Any suggested fixes

## Security Best Practices

### For Users
- Use strong, unique passwords
- Enable two-factor authentication (if available)
- Regularly review account activity
- Log out from shared computers

### For Developers
- Never commit secrets to repository
- Use environment variables for sensitive data
- Keep dependencies updated
- Follow OWASP guidelines

## Security Headers

The application implements the following security headers:
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: SAMEORIGIN`
- `X-XSS-Protection: 1; mode=block`
- `Referrer-Policy: strict-origin-when-cross-origin`