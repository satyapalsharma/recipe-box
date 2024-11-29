# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.x     | :white_check_mark: |
| < 1.0   | :x:                |

Only the latest major release (1.x) receives security patches.

---

## Reporting a Vulnerability

We take security seriously. If you discover a vulnerability, please follow these steps:

1. **Do NOT** open a public GitHub issue for the vulnerability.
2. Email us at **security@example.com** with:
   - A description of the vulnerability and its potential impact.
   - Steps to reproduce (including proof-of-concept code if applicable).
   - The version(s) affected.
   - Suggested remediation (if any).
3. You will receive an acknowledgement within **5 business days**.
4. We will investigate and respond with a fix timeline within **10 business days**.
5. Once a fix is ready, we will coordinate a public disclosure and credit you (unless you prefer to remain anonymous).

---

## Security Best Practices for Contributors

- Never commit secrets, API keys, or credentials to the repository.
- Use parameterised queries / ORM to prevent SQL injection.
- Validate and sanitise all user input (Pydantic models handle most of this).
- Keep dependencies up to date; review Dependabot PRs promptly.
- Use HTTPS in production; never transmit credentials over plain HTTP.
- Hash passwords with bcrypt or stronger; never store plaintext passwords.

