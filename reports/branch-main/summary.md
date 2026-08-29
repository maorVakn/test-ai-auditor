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
| ! HIGH | `bandit` | `vulnerable_app.py:15` | `B602` | Fix B602: Address `subprocess.Popen` with `shell=True` in `vulnerable_app.py` at line 15. Rewrite the call to pass arguments as a list to prevent command injection. |
| ! HIGH | `bandit` | `vulnerable_app.py:20` | `B324` | Fix B324: Replace weak MD5 hash with a stronger algorithm (e.g., SHA-256) in `vulnerable_app.py` at line 20 for security-sensitive operations. |
| ! HIGH | `bandit` | `vulnerable_app.py:49` | `B201` | Fix B201: Disable Flask debug mode (`debug=False`) in `vulnerable_app.py` at line 49 for production environments to prevent arbitrary code execution via the Werkzeug debugger. |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:8` | `aws_access_key` | Vulnerability: Exposed AWS Access Key. Severity: HIGH. File: vulnerable_app.py:8. Recommendation: Rotate and remove the hardcoded key, use a secret manager (CWE-798). |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:9` | `base64_high_entropy_string` | Vulnerability: Exposed High Entropy Base64 String (potential secret). Severity: HIGH. File: vulnerable_app.py:9. Recommendation: Verify, then revoke/rotate and secure the secret (CWE-798). |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:9` | `secret_keyword` | Vulnerability: Hardcoded secret keyword (potential credential). Severity: HIGH. File: vulnerable_app.py:9. Recommendation: Verify, then revoke/rotate and secure the secret via a manager (CWE-798). |
| ! HIGH | `detect-secrets` | `vulnerable_app.py:10` | `secret_keyword` | Vulnerability: Hardcoded secret keyword (potential credential). Severity: HIGH. File: vulnerable_app.py:10. Recommendation: Verify, then revoke/rotate and secure the secret via a manager (CWE-798). |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:25` | `B608` | Fix B608: Prevent SQL injection in `vulnerable_app.py` at line 25 by using parameterized queries or an ORM instead of string concatenation for SQL statements. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:32` | `B506` | Fix B506: Replace `yaml.load()` with `yaml.safe_load()` in `vulnerable_app.py` at line 32 to prevent unsafe deserialization and arbitrary code execution. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:37` | `B307` | Fix B307: Replace `eval()` with `ast.literal_eval()` or an alternative safe parsing method in `vulnerable_app.py` at line 37 to prevent arbitrary code execution. |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:42` | `B310` | Fix B310: Validate URL schemes for `urllib.urlopen` in `vulnerable_app.py` at line 42 to prevent access to unintended local files or internal resources (SSRF). |
| ^ MEDIUM | `bandit` | `vulnerable_app.py:49` | `B104` | Fix B104: Restrict network interface binding in `vulnerable_app.py` at line 49 to specific, trusted IPs instead of `0.0.0.0` to reduce exposure. |
| i LOW | `bandit` | `vulnerable_app.py:2` | `B404` | Fix B404: Insecure use of subprocess module in `vulnerable_app.py` at line 2. Ensure `subprocess` calls do not allow command injection by avoiding `shell=True` and sanitizing inputs. |
| i LOW | `bandit` | `vulnerable_app.py:9` | `B105` | Fix B105: Remove hardcoded password from `vulnerable_app.py` at line 9. Use secure environment variables or a secrets management system instead. |
| i LOW | `bandit` | `vulnerable_app.py:10` | `B105` | Fix B105: Remove hardcoded password from `vulnerable_app.py` at line 10. Use secure environment variables or a secrets management system instead. |
| i LOW | `bandit` | `vulnerable_app.py:53` | `B605` | Fix B605: Refactor process start in `vulnerable_app.py` at line 53 to avoid using a shell (e.g., `shell=True`) to prevent potential command injection vulnerabilities. |
| i LOW | `bandit` | `vulnerable_app.py:53` | `B607` | Vulnerability: Unsafe process execution. Severity: LOW. File: vulnerable_app.py:53. Recommendation: Use a fully qualified path for executables to prevent command injection (CWE-78). |


**AI:** Gemini enrichment completed.
