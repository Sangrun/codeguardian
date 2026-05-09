# Code Review Report: sample

- **Generated**: 2026-05-08T22:25:12.405313
- **Project Path**: `Z:\Mimo test\examples\sample_project`

## Summary

| Metric | Value |
|--------|-------|
| Overall Score | 0/100 (F) |
| Total Issues | 70 |

### Severity Distribution

| Severity | Count |
|----------|-------|
| CRITICAL | 3 |
| HIGH | 10 |
| MEDIUM | 10 |
| LOW | 46 |
| INFO | 1 |

### Category Distribution

| Category | Count |
|----------|-------|
| architecture | 2 |
| code_quality | 10 |
| security | 9 |
| performance | 22 |
| style | 27 |

## Metrics

- **Total Files**: 3
- **Lines of Code**: 294
- **Lines of Comments**: 9
- **Functions**: 36
- **Classes**: 1
- **Avg Cyclomatic Complexity**: 12.0
- **Comment Ratio**: 3.06%

## Issues

### [CRITICAL] Hardcoded API Key

- **Rule**: `SEC-001`
- **Category**: security
- **File**: `app.py:11`

Detected hardcoded api key in source code. Secrets should never be committed to version control. Use environment variables or a secure vault.

**Code:**
```
API_KEY = "sk-abcdefghijklmnopqrstuvwxyz123456"
```

**Fix:** Move the secret to an environment variable or use a secret management service.

**Example:**
```
# Use environment variables
import os
API_KEY = os.getenv('API_KEY')
```

---

### [CRITICAL] Hardcoded OpenAI API Key

- **Rule**: `SEC-001`
- **Category**: security
- **File**: `app.py:11`

Detected hardcoded openai api key in source code. Secrets should never be committed to version control. Use environment variables or a secure vault.

**Code:**
```
API_KEY = "sk-abcdefghijklmnopqrstuvwxyz123456"
```

**Fix:** Move the secret to an environment variable or use a secret management service.

**Example:**
```
# Use environment variables
import os
API_KEY = os.getenv('API_KEY')
```

---

### [CRITICAL] Hardcoded Password

- **Rule**: `SEC-001`
- **Category**: security
- **File**: `app.py:12`

Detected hardcoded password in source code. Secrets should never be committed to version control. Use environment variables or a secure vault.

**Code:**
```
DATABASE_PASSWORD = "super_secret_password_123"
```

**Fix:** Move the secret to an environment variable or use a secret management service.

**Example:**
```
# Use environment variables
import os
API_KEY = os.getenv('API_KEY')
```

---

### [HIGH] Very High Cyclomatic Complexity

- **Rule**: `QUAL-001`
- **Category**: code_quality
- **File**: `app.py:1`

File has cyclomatic complexity of 34. High complexity makes code difficult to test and maintain. Consider refactoring into smaller functions.

**Fix:** Break down complex functions into smaller, single-purpose functions.

---

### [HIGH] Deeply Nested Loops

- **Rule**: `PERF-001`
- **Category**: performance
- **File**: `app.py:25`

Detected 3 levels of nested loops. Time complexity is O(n^3), which can cause severe performance degradation with large datasets.

**Code:**
```
for deep_item in sub_item:
```

**Fix:** Consider using more efficient algorithms, data structures, or database operations to avoid deep nesting.

---

### [HIGH] Potential XSS Vulnerability

- **Rule**: `SEC-003`
- **Category**: security
- **File**: `app.py:47`

Unsafe template rendering (Flask) detected. User input may be rendered without proper escaping.

**Code:**
```
return render_template_string(html)
```

**Fix:** Always escape user input before rendering in HTML context.

**Example:**
```
# Safe: Use textContent instead of innerHTML
element.textContent = userInput
```

---

### [HIGH] Unsafe Function Call: eval()

- **Rule**: `SEC-004`
- **Category**: security
- **File**: `app.py:53`

eval() can lead to arbitrary code execution. Avoid using it with untrusted input.

**Code:**
```
eval(request.args.get("cmd", ""))
```

**Fix:** Replace eval() with a safer alternative or validate all inputs.

---

### [HIGH] Potential N+1 Query Problem

- **Rule**: `PERF-003`
- **Category**: performance
- **File**: `app.py:115`

Database query detected inside a loop. This causes N+1 queries (1 for the list + N for each item), severely impacting performance.

**Code:**
```
for user in self.users:
```

**Fix:** Use JOIN/fetch_related/eager loading to fetch all related data in a single query.

**Example:**
```
# Django: Use select_related or prefetch_related
users = User.objects.prefetch_related('posts').all()
```

---

### [HIGH] Potential N+1 Query Problem

- **Rule**: `PERF-003`
- **Category**: performance
- **File**: `app.py:134`

Database query detected inside a loop. This causes N+1 queries (1 for the list + N for each item), severely impacting performance.

**Code:**
```
for user in self.users:
```

**Fix:** Use JOIN/fetch_related/eager loading to fetch all related data in a single query.

**Example:**
```
# Django: Use select_related or prefetch_related
users = User.objects.prefetch_related('posts').all()
```

---

### [HIGH] Potential N+1 Query Problem

- **Rule**: `PERF-003`
- **Category**: performance
- **File**: `app.py:141`

Database query detected inside a loop. This causes N+1 queries (1 for the list + N for each item), severely impacting performance.

**Code:**
```
for user in self.users:
```

**Fix:** Use JOIN/fetch_related/eager loading to fetch all related data in a single query.

**Example:**
```
# Django: Use select_related or prefetch_related
users = User.objects.prefetch_related('posts').all()
```

---

### [HIGH] Unsafe Function Call: pickle.loads()

- **Rule**: `SEC-004`
- **Category**: security
- **File**: `app.py:173`

pickle.loads() can lead to insecure deserialization. Avoid using it with untrusted input.

**Code:**
```
self.users = pickle.loads(data)
```

**Fix:** Replace pickle.loads() with a safer alternative or validate all inputs.

---

### [HIGH] Bare Except Clause

- **Rule**: `QUAL-006`
- **Category**: code_quality
- **File**: `app.py:252`

A bare 'except:' clause catches all exceptions including SystemExit and KeyboardInterrupt. This can mask critical errors.

**Code:**
```
except:
```

**Fix:** Catch specific exceptions instead of all exceptions.

**Example:**
```
try:
    ...
except ValueError as e:
    logger.error(f'Invalid value: {e}')
```

---

### [HIGH] Bare Except Clause

- **Rule**: `QUAL-006`
- **Category**: code_quality
- **File**: `app.py:257`

A bare 'except:' clause catches all exceptions including SystemExit and KeyboardInterrupt. This can mask critical errors.

**Code:**
```
except:
```

**Fix:** Catch specific exceptions instead of all exceptions.

**Example:**
```
try:
    ...
except ValueError as e:
    logger.error(f'Invalid value: {e}')
```

---

### [MEDIUM] God Module/File

- **Rule**: `ARCH-002`
- **Category**: architecture
- **File**: `app.py:1`

File contains 33 functions but only 1 class. This suggests the file has too many responsibilities (God Object anti-pattern).

**Fix:** Split the file into multiple modules, each with a single responsibility.

---

### [MEDIUM] Potential Memory Leak: Global variable modification

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:16`

Global variable modification can cause memory to grow unbounded over time.

**Code:**
```
# Global cache - MEMORY LEAK ISSUE
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [MEDIUM] Nested Loops Detected

- **Rule**: `PERF-002`
- **Category**: performance
- **File**: `app.py:24`

Two levels of nested loops detected. Time complexity is O(n^2). Consider optimizing with hash maps or database queries.

**Code:**
```
for sub_item in item:
```

**Fix:** Use a dictionary/hash map for O(1) lookups instead of nested iteration.

---

### [MEDIUM] Weak Cryptography: MD5

- **Rule**: `SEC-005`
- **Category**: security
- **File**: `app.py:60`

MD5 is used. MD5 is cryptographically broken. Use modern alternatives like SHA-256, AES-GCM, or secrets module.

**Code:**
```
hashed = hashlib.md5(password.encode()).hexdigest()
```

**Fix:** Replace MD5 with a secure alternative.

---

### [MEDIUM] God Class

- **Rule**: `ARCH-003`
- **Category**: architecture
- **File**: `app.py:64`

Class 'userManager' appears to have too many methods (28+). Consider splitting into smaller, focused classes.

**Fix:** Apply the Single Responsibility Principle. Extract related methods into separate classes.

---

### [MEDIUM] Weak Cryptography: MD5

- **Rule**: `SEC-005`
- **Category**: security
- **File**: `app.py:185`

MD5 is used. MD5 is cryptographically broken. Use modern alternatives like SHA-256, AES-GCM, or secrets module.

**Code:**
```
return hashlib.md5(password.encode()).hexdigest()
```

**Fix:** Replace MD5 with a secure alternative.

---

### [MEDIUM] Weak Cryptography: random.random

- **Rule**: `SEC-005`
- **Category**: security
- **File**: `app.py:192`

random.random is used. Not cryptographically secure. Use modern alternatives like SHA-256, AES-GCM, or secrets module.

**Code:**
```
return str(random.random())
```

**Fix:** Replace random.random with a secure alternative.

---

### [MEDIUM] Blocking Call: Synchronous HTTP request

- **Rule**: `PERF-005`
- **Category**: performance
- **File**: `app.py:231`

Synchronous HTTP request blocks the execution thread. In async/concurrent contexts, this reduces throughput.

**Code:**
```
response = requests.get("https://api.example.com/data")
```

**Fix:** Use async/await equivalents or run blocking operations in a thread pool.

---

### [MEDIUM] HACK Comment Found

- **Rule**: `QUAL-005`
- **Category**: code_quality
- **File**: `app.py:263`

A 'HACK' comment was found in the code. These indicate unfinished work or known issues that should be addressed.

**Code:**
```
# HACK: Temporary workaround
```

**Fix:** Resolve the issue described in the comment or create a proper issue/ticket to track it.

---

### [MEDIUM] XXX Comment Found

- **Rule**: `QUAL-005`
- **Category**: code_quality
- **File**: `app.py:264`

A 'XXX' comment was found in the code. These indicate unfinished work or known issues that should be addressed.

**Code:**
```
# XXX: Don't forget to fix this
```

**Fix:** Resolve the issue described in the comment or create a proper issue/ticket to track it.

---

### [LOW] Class Name Not PascalCase

- **Rule**: `STYLE-002`
- **Category**: style
- **File**: `app.py:64`

Class 'userManager' should use PascalCase (start with uppercase).

**Code:**
```
class userManager:
```

**Fix:** Rename the class to start with an uppercase letter.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:68`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.users = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:69`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.data = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:70`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.cache = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:80`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.fields = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:81`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.relations = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:84`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.options = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:86`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.tags = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:89`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.logs = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:90`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.errors = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:91`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.warnings = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:92`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.info = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:93`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.debug = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:94`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.trace = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Line Too Long

- **Rule**: `STYLE-001`
- **Category**: style
- **File**: `app.py:96`

Line exceeds 120 characters (277 chars). Long lines reduce readability.

**Code:**
```
    def add_user(self, name, email, password, role, status, created_at, updated_at, deleted_at, avat...
```

**Fix:** Break the line into multiple lines or use intermediate variables.

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:96`

Function 'add_user' is missing a docstring.

**Code:**
```
def add_user(self, name, email, password, role, status, created_at, updated_at, deleted_at, avatar, bio, phone, address, city, country, zip_code, timezone, language, preferences, permissions, tokens, sessions, notifications, messages, activities, logs, settings, metadata):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:111`

Function 'get_all_users' is missing a docstring.

**Code:**
```
def get_all_users(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:114`

Function 'find_user' is missing a docstring.

**Code:**
```
def find_user(self, user_id):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:120`

Function 'update_user' is missing a docstring.

**Code:**
```
def update_user(self, user_id, data):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:126`

Function 'delete_user' is missing a docstring.

**Code:**
```
def delete_user(self, user_id):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:132`

Function 'search_users' is missing a docstring.

**Code:**
```
def search_users(self, query):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:139`

Function 'filter_users' is missing a docstring.

**Code:**
```
def filter_users(self, role=None, status=None):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:148`

Function 'sort_users' is missing a docstring.

**Code:**
```
def sort_users(self, field, direction="asc"):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:151`

Function 'paginate_users' is missing a docstring.

**Code:**
```
def paginate_users(self, page=1, per_page=10):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:156`

Function 'count_users' is missing a docstring.

**Code:**
```
def count_users(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:159`

Function 'export_users' is missing a docstring.

**Code:**
```
def export_users(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:163`

Function 'import_users' is missing a docstring.

**Code:**
```
def import_users(self, data):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:167`

Function 'backup_users' is missing a docstring.

**Code:**
```
def backup_users(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:171`

Function 'restore_users' is missing a docstring.

**Code:**
```
def restore_users(self, data):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:175`

Function 'validate_user' is missing a docstring.

**Code:**
```
def validate_user(self, user):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:184`

Function 'hash_password' is missing a docstring.

**Code:**
```
def hash_password(self, password):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:187`

Function 'check_password' is missing a docstring.

**Code:**
```
def check_password(self, password, hashed):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:190`

Function 'generate_token' is missing a docstring.

**Code:**
```
def generate_token(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:194`

Function 'verify_token' is missing a docstring.

**Code:**
```
def verify_token(self, token):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:197`

Function 'log_activity' is missing a docstring.

**Code:**
```
def log_activity(self, action, user_id=None):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:200`

Function 'get_logs' is missing a docstring.

**Code:**
```
def get_logs(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:203`

Function 'clear_logs' is missing a docstring.

**Code:**
```
def clear_logs(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Potential Memory Leak: List accumulation in class

- **Rule**: `PERF-004`
- **Category**: performance
- **File**: `app.py:204`

List accumulation in class can cause memory to grow unbounded over time.

**Code:**
```
self.logs = []
```

**Fix:** Ensure proper cleanup, use bounded collections, or remove references when no longer needed.

---

### [LOW] Missing Function Docstring

- **Rule**: `STYLE-007`
- **Category**: style
- **File**: `app.py:206`

Function 'get_stats' is missing a docstring.

**Code:**
```
def get_stats(self):
```

**Fix:** Add a docstring describing the function's purpose, parameters, and return value.

**Example:**
```
def my_function():
    """Brief description.
    
    Returns:
        Description of return value.
    """
```

---

### [LOW] Function Name Not snake_case

- **Rule**: `STYLE-003`
- **Category**: style
- **File**: `app.py:214`

Function 'VeryImportantFunction' should use snake_case (lowercase with underscores).

**Code:**
```
def VeryImportantFunction(data, flag, mode, option, config, settings, params, args, kwargs):
```

**Fix:** Rename the function to use lowercase with underscores.

---

### [LOW] Debug Code: print() statement

- **Rule**: `QUAL-008`
- **Category**: code_quality
- **File**: `app.py:224`

print() statement found in production code. Debug statements should be removed before deployment.

**Code:**
```
print("Deep nesting!")
```

**Fix:** Remove debug statements or replace with proper logging.

---

### [LOW] Debug Code: print() statement

- **Rule**: `QUAL-008`
- **Category**: code_quality
- **File**: `app.py:244`

print() statement found in production code. Debug statements should be removed before deployment.

**Code:**
```
print(f"Processing: {item}")
```

**Fix:** Remove debug statements or replace with proper logging.

---

### [LOW] Blocking Call: Synchronous file read

- **Rule**: `PERF-005`
- **Category**: performance
- **File**: `app.py:256`

Synchronous file read blocks the execution thread. In async/concurrent contexts, this reduces throughput.

**Code:**
```
data = open("file.txt").read()
```

**Fix:** Use async/await equivalents or run blocking operations in a thread pool.

---

### [LOW] TODO Comment Found

- **Rule**: `QUAL-005`
- **Category**: code_quality
- **File**: `app.py:261`

A 'TODO' comment was found in the code. These indicate unfinished work or known issues that should be addressed.

**Code:**
```
# TODO: Refactor this mess
```

**Fix:** Resolve the issue described in the comment or create a proper issue/ticket to track it.

---

### [LOW] FIXME Comment Found

- **Rule**: `QUAL-005`
- **Category**: code_quality
- **File**: `app.py:262`

A 'FIXME' comment was found in the code. These indicate unfinished work or known issues that should be addressed.

**Code:**
```
# FIXME: Memory leak here
```

**Fix:** Resolve the issue described in the comment or create a proper issue/ticket to track it.

---

### [LOW] Debug Code: print() statement

- **Rule**: `QUAL-008`
- **Category**: code_quality
- **File**: `app.py:267`

print() statement found in production code. Debug statements should be removed before deployment.

**Code:**
```
print("Starting app...")
```

**Fix:** Remove debug statements or replace with proper logging.

---

### [INFO] Constant Not UPPER_CASE

- **Rule**: `STYLE-004`
- **Category**: style
- **File**: `app.py:8`

Constant 'app' should use UPPER_CASE naming.

**Code:**
```
app = Flask(__name__)
```

**Fix:** Rename the constant to use all uppercase letters.

---
