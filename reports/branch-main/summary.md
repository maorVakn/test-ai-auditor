## Security audit report

**Total findings:** 19

| Severity | Count |
| --- | ---: |
| HIGH | 7 |
| MEDIUM | 7 |
| LOW | 5 |
| UNRATED | 0 |

**Cache:** scanned 4 changed file(s), skipped 0 unchanged file(s).

### Findings

| Severity | Tool | Location | Rule | Fix prompt |
| --- | --- | --- | --- | --- |
| ! HIGH | `bandit` | `vulnerable_app.py:15` | `B602` | Fix security finding B602 in vulnerable_app.py:15. Issue: `subprocess.Popen` uses `shell=True`, creating a severe command injection risk if user input is involved. Refactor to use a list of arguments and avoid `shell=Tr... |
| ! HIGH | `bandit` | `vulnerable_app.py:20` | `B324` | Fix security finding B324 in vulnerable_app.py:20. Issue: Weak MD5 hash used for security-sensitive operation. Replace MD5 with a cryptographically strong algorithm (e.g., SHA-256, bcrypt). |
| ! HIGH | `bandit` | `vulnerable_app.py:49` | `B201` | Fix security finding B201 in vulnerable_app.py:49. Issue: Flask app running with `debug=True` in production, enabling arbitrary code execution. Set `debug=False` for production deployments. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:8` | `aws_access_key` | Fix security finding aws_access_key in vulnerable_app.py:8: Hardcoded AWS access key detected. Revoke and rotate immediately. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:9` | `base64_high_entropy_string` | Fix security finding base64_high_entropy_string in vulnerable_app.py:9: High entropy secret identified. Verify and rotate if necessary. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:9` | `secret_keyword` | Fix security finding secret_keyword in vulnerable_app.py:9: Secret detected. Remove from codebase and use an environment variable. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:10` | `secret_keyword` | Fix security finding secret_keyword in vulnerable_app.py:10: Hardcoded secret identified. Replace with secure secret management. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:25` | `B608` | Fix security finding B608 in vulnerable_app.py:25. Issue: SQL query constructed via string concatenation, risking SQL injection. Implement parameterized queries to prevent this vulnerability. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:32` | `B506` | Fix security finding B506 in vulnerable_app.py:32. Issue: Unsafe `yaml.load()` used, risking arbitrary code execution via deserialization. Replace with `yaml.safe_load()` for secure parsing of untrusted YAML. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:37` | `B307` | Fix security finding B307 in vulnerable_app.py:37. Issue: `eval()` function used, posing arbitrary code execution risk if input is untrusted. Replace with `ast.literal_eval()` for safe evaluation of literals. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:42` | `B310` | Fix security finding B310 in vulnerable_app.py:42. Issue: `urllib.urlopen` used, risking SSRF or local file access if URLs are untrusted. Implement strict URL validation and whitelisting. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:49` | `B104` | Fix security finding B104 in vulnerable_app.py:49. Issue: Application binds to all network interfaces (`0.0.0.0`), risking unintended exposure. Restrict binding to specific, necessary interfaces. |
| ^ MEDIUM | `semgrep` | `.github/workflows/security-scan.yml:17` | `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` | Fix security finding for GitHub Action in .github/workflows/security-scan.yml:17: Pin the action to a specific full-length commit SHA. |
| ^ MEDIUM | `semgrep` | `.github/workflows/security-scan.yml:19` | `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` | Fix security finding for GitHub Action in .github/workflows/security-scan.yml:19: Replace mutable tag with a specific commit SHA. |
| i LOW | `bandit` | `vulnerable_app.py:2` | `B404` | Fix security finding B404 in vulnerable_app.py:2. Issue: The `subprocess` module is imported, which can lead to command injection if not handled carefully. Review usage to prevent arbitrary command execution. |
| i LOW | `bandit` | `vulnerable_app.py:9` | `B105` | Fix security finding B105 in vulnerable_app.py:9. Issue: Hardcoded password detected. Remove sensitive credentials from source code and use a secure secrets management solution. |
| i LOW | `bandit` | `vulnerable_app.py:10` | `B105` | Fix security finding B105 in vulnerable_app.py:10. Issue: Hardcoded password detected. Securely manage credentials outside of the source code to prevent exposure. |
| i LOW | `bandit` | `vulnerable_app.py:53` | `B605` | Fix security finding B605 in vulnerable_app.py:53. Issue: Process started with `shell=True`, creating potential for future command injection vulnerabilities. Refactor to execute processes without `shell=True`. |
| i LOW | `bandit` | `vulnerable_app.py:53` | `B607` | Fix security finding B607 in vulnerable_app.py:53: Use an absolute path instead of a partial path to prevent command hijacking. |


**AI:** Gemini enrichment completed.
