# Query Patterns Reference

Effective query patterns for different code search scenarios using acetool.

## Table of Contents

1. [Finding Implementation](#finding-implementation)
2. [Understanding Architecture](#understanding-architecture)
3. [Bug Investigation](#bug-investigation)
4. [Refactoring Context](#refactoring-context)
5. [API Integration](#api-integration)
6. [Configuration](#configuration)
7. [Testing](#testing)
8. [Security](#security)

---

## Finding Implementation

### Authentication Logic
```
Query: "我想找到用户认证和登录的实现。关键词：authentication login password verify token"
```

```
Query: "Where is JWT token generation and validation implemented? Keywords: JWT sign verify decode"
```

### Database Operations
```
Query: "数据库连接和查询的实现在哪里？关键词：database connection query execute pool"
```

```
Query: "Find where database transactions are managed. Keywords: transaction commit rollback begin"
```

### API Endpoints
```
Query: "REST API 端点的定义和路由配置。关键词：API endpoint route handler controller"
```

```
Query: "Find GraphQL resolvers and schema definitions. Keywords: GraphQL resolver schema query mutation"
```

---

## Understanding Architecture

### Service Layer
```
Query: "服务层的架构和业务逻辑实现。关键词：service business logic layer architecture"
```

### Data Flow
```
Query: "Find how data flows from HTTP request to database. Keywords: request middleware controller service repository"
```

### Dependency Injection
```
Query: "依赖注入的配置和实现。关键词：dependency injection container provider"
```

### Middleware Pipeline
```
Query: "Locate middleware registration and execution order. Keywords: middleware pipeline chain use"
```

---

## Bug Investigation

### Error Handling
```
Query: "查找错误处理和异常捕获的实现。关键词：error handling exception catch try throw"
```

### Null/Undefined Checks
```
Query: "Find where null pointer or undefined errors might occur. Keywords: null check undefined optional"
```

### Memory Leaks
```
Query: "Locate potential memory leaks in event listeners. Keywords: addEventListener removeEventListener cleanup dispose"
```

### Race Conditions
```
Query: "查找可能的竞态条件和并发问题。关键词：concurrent race condition mutex lock"
```

---

## Refactoring Context

### Code Duplication
```
Query: "Find similar implementations of user validation. Keywords: validate user input check"
```

### Legacy Code
```
Query: "Locate deprecated API usage that needs updating. Keywords: deprecated legacy old api"
```

### Hard-coded Values
```
Query: "查找硬编码的配置值和常量。关键词：hardcoded constant config value"
```

### Tight Coupling
```
Query: "Find tightly coupled components that need decoupling. Keywords: import require dependency coupling"
```

---

## API Integration

### External API Calls
```
Query: "第三方 API 调用的实现。关键词：HTTP request fetch axios external API"
```

### API Client Configuration
```
Query: "Find API client initialization and configuration. Keywords: client config baseURL timeout headers"
```

### Retry Logic
```
Query: "重试逻辑和错误恢复机制。关键词：retry backoff exponential timeout"
```

### API Response Handling
```
Query: "Find how API responses are parsed and validated. Keywords: response parse validate schema"
```

---

## Configuration

### Environment Variables
```
Query: "环境变量的读取和使用。关键词：environment variable env config dotenv"
```

### Feature Flags
```
Query: "Locate feature flag definitions and usage. Keywords: feature flag toggle enable disable"
```

### Application Initialization
```
Query: "应用启动和初始化流程。关键词：startup initialization bootstrap main"
```

### Logging Configuration
```
Query: "Find logging setup and configuration. Keywords: logger log config level transport"
```

---

## Testing

### Test Setup
```
Query: "测试的设置和拆卸逻辑。关键词：test setup teardown beforeEach afterEach"
```

### Mock Objects
```
Query: "Find mock and stub implementations in tests. Keywords: mock stub spy fake test"
```

### Integration Tests
```
Query: "集成测试的实现。关键词：integration test e2e end-to-end"
```

### Test Data
```
Query: "Locate test fixtures and seed data. Keywords: fixture seed data factory test"
```

---

## Security

### Authentication Middleware
```
Query: "认证中间件的实现。关键词：auth middleware guard authenticate authorize"
```

### Input Validation
```
Query: "Find input sanitization and validation logic. Keywords: sanitize validate input xss injection"
```

### CSRF Protection
```
Query: "CSRF 保护的实现。关键词：CSRF token protection middleware"
```

### SQL Injection Prevention
```
Query: "Locate parameterized queries and prepared statements. Keywords: parameterized query prepared statement bind"
```

---

## Tips for Better Queries

### 1. Use Natural Language + Keywords
Combine descriptive natural language with technical keywords:

**Good:**
```
"我想找到文件上传时处理分块合并的代码。关键词：upload chunk merge multipart"
```

**Bad:**
```
"upload"  # Too generic
```

### 2. Specify Context
Include the domain or feature area:

**Good:**
```
"Find user profile update logic in the user service. Keywords: profile update patch user"
```

**Bad:**
```
"Find update logic"  # Too vague
```

### 3. Include Technical Terms
Use specific technical vocabulary related to your stack:

**Good:**
```
"Locate React hooks usage for state management. Keywords: useState useEffect useContext hook"
```

**Bad:**
```
"Find state code"  # Not specific enough
```

### 4. Iterate and Refine
If first query doesn't return good results, try different wording:

**Iteration 1:**
```
"Find caching implementation"
```

**Iteration 2 (refined):**
```
"Locate cache layer with Redis or memory caching. Keywords: cache redis set get expire"
```

### 5. Specify What You're Looking For
Be explicit about the type of code you want:

- "Find **function definition**"
- "Locate **configuration**"
- "Show **usage examples**"
- "Find **initialization code**"

---

## Common Patterns by Language

### Python
```
Query: "Find Flask route handlers. Keywords: @app.route decorator endpoint"
Query: "Locate SQLAlchemy models. Keywords: db.Model Base declarative"
Query: "Find pytest fixtures. Keywords: @pytest.fixture conftest"
```

### JavaScript/TypeScript
```
Query: "Find Express middleware. Keywords: app.use req res next middleware"
Query: "Locate React components. Keywords: component JSX useState props"
Query: "Find async/await usage. Keywords: async await promise then catch"
```

### Go
```
Query: "Find HTTP handlers. Keywords: http.HandleFunc ServeHTTP handler"
Query: "Locate goroutine usage. Keywords: go goroutine channel select"
Query: "Find struct definitions. Keywords: type struct interface"
```

### Java
```
Query: "Find Spring controllers. Keywords: @Controller @RestController @RequestMapping"
Query: "Locate JPA entities. Keywords: @Entity @Table @Column"
Query: "Find dependency injection. Keywords: @Autowired @Inject @Bean"
```

---

## Anti-Patterns (What NOT to Do)

❌ **Too Generic:**
```
"Find function"  # Which function? What does it do?
```

❌ **Only Keywords:**
```
"user auth login"  # No context or description
```

❌ **Too Specific (Exact Names):**
```
"Find function getUserById"  # Use grep for exact names
```

❌ **Mixed Languages:**
```
"查找 authentication 的 implementation"  # Use one language consistently
```

✅ **Good Examples:**
```
"我想找到用户认证流程的实现，包括密码验证和 token 生成。关键词：authentication login password verify JWT token"

"Find where HTTP requests are retried on failure. Keywords: retry backoff exponential timeout error"

"Locate the initialization of database connection pool. Keywords: database pool connection init config"
```
