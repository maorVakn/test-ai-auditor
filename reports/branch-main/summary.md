## Security audit report

**Total findings:** 17

| Severity | Count |
| --- | ---: |
| HIGH | 7 |
| MEDIUM | 5 |
| LOW | 5 |
| UNRATED | 0 |

**Cache:** scanned 4 changed file(s), skipped 0 unchanged file(s).

### Findings

| Severity | Tool | Location | Rule | Fix prompt |
| --- | --- | --- | --- | --- |
| ! HIGH | `bandit` | `vulnerable_app.py:15` | `B602` | Secure the subprocess call in vulnerable_app.py:15 by setting shell=False and passing arguments as an array instead of a string. |
| ! HIGH | `bandit` | `vulnerable_app.py:20` | `B324` | Update the hashing function at vulnerable_app.py:20 to use a cryptographically secure algorithm like SHA-256 instead of MD5. |
| ! HIGH | `bandit` | `vulnerable_app.py:49` | `B201` | Disable debug mode at vulnerable_app.py:49 to secure the application against remote code execution during deployment. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:8` | `aws_access_key` | Remediate exposed AWS Access Key (aws_access_key) in vulnerable_app.py:8. Issue: Hardcoded credential. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:9` | `base64_high_entropy_string` | Resolve base64_high_entropy_string in vulnerable_app.py:9. Issue: Potentially hardcoded obfuscated secret. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:9` | `secret_keyword` | Address secret_keyword finding in vulnerable_app.py:9. Issue: Hardcoded sensitive information. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:10` | `secret_keyword` | Address secret_keyword finding in vulnerable_app.py:10. Issue: Hardcoded sensitive information. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:25` | `B608` | Implement parameterized queries at vulnerable_app.py:25 to sanitize input and prevent SQL injection attacks. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:32` | `B506` | Switch to yaml.safe_load() at vulnerable_app.py:32 to safely deserialize user-provided YAML inputs. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:37` | `B307` | Replace the dangerous eval() call in vulnerable_app.py:37 with ast.literal_eval() or a structured data parser. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:42` | `B310` | Apply protocol validation to the URL request at vulnerable_app.py:42 to prevent SSRF vulnerabilities. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:49` | `B104` | Update the host binding configuration at vulnerable_app.py:49 to restrict access to local network interfaces only. |
| i LOW | `bandit` | `vulnerable_app.py:2` | `B404` | Refactor the import of 'subprocess' in vulnerable_app.py:2 to ensure that any execution of system processes is done using secure practices and hardened input handling. |
| i LOW | `bandit` | `vulnerable_app.py:9` | `B105` | Remove hardcoded credentials found at vulnerable_app.py:9 and migrate them to an external secrets vault or configuration file. |
| i LOW | `bandit` | `vulnerable_app.py:10` | `B105` | Eliminate the hardcoded password at vulnerable_app.py:10 by implementing an secure environment variable retrieval pattern. |
| i LOW | `bandit` | `vulnerable_app.py:53` | `B605` | Refactor the process execution at vulnerable_app.py:53 to bypass the system shell, which improves overall security posture. |
| i LOW | `bandit` | `vulnerable_app.py:53` | `B607` | Address B607: Prevent command injection by specifying full executable paths in vulnerable_app.py:53. |


**AI:** Gemini enrichment completed.
