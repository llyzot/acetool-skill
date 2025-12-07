# Acetool Usage Priorities and Decision Tree

## Decision Tree for Code Search

```
User asks about code?
    │
    ├─ "Where is X?" ──────────────────────► USE ACETOOL
    ├─ "How does Y work?" ─────────────────► USE ACETOOL
    ├─ "Find implementation of Z" ─────────► USE ACETOOL
    ├─ "Understand project structure" ─────► USE ACETOOL
    ├─ Before editing any code ────────────► USE ACETOOL (gather context)
    ├─ User says: search/find/locate ──────► USE ACETOOL
    │
    └─ Exact string match needed ─────────► Use grep (only this case)
```

## Proactive Usage Examples

### ✅ CORRECT: Proactive acetool usage

**Scenario 1: User asks about code location**
```
User: "这个项目的认证逻辑在哪里？"

Claude thinks: User asks "where is" → TRIGGER ACETOOL
Claude action: Immediately run acetool search
Claude response: [After search] "认证逻辑主要在以下文件中..."
```

**Scenario 2: Before editing code**
```
User: "修改登录功能，添加双因素认证"

Claude thinks: Need to edit code → MUST gather context first → TRIGGER ACETOOL
Claude action: Run acetool to find login implementation
Claude response: [After search] "我先搜索了登录功能的实现，主要在 auth/login.py..."
```

**Scenario 3: Understanding architecture**
```
User: "这个项目是什么架构？"

Claude thinks: Architecture question → TRIGGER ACETOOL
Claude action: Search for "application entry point architecture structure"
Claude response: [After search] "这是一个 MVC 架构，入口在..."
```

### ❌ INCORRECT: Passive behavior

**Bad Example 1: Waiting for explicit instruction**
```
User: "找一下错误处理的代码"

❌ Claude: "我可以帮你搜索，要用 acetool 吗？"
✅ Claude: [Immediately runs acetool search] "我搜索了错误处理代码..."
```

**Bad Example 2: Using wrong tool**
```
User: "查找数据库连接的实现"

❌ Claude: [Uses grep to search "database connection"]
✅ Claude: [Uses acetool with semantic query]
```

**Bad Example 3: Skipping search**
```
User: "我想添加缓存功能"

❌ Claude: "好的，我可以添加缓存..." [直接编辑]
✅ Claude: [First search existing caching code] "我先搜索了现有的缓存实现..."
```

## Priority Matrix

| User Intent | Tool Priority | Reasoning |
|------------|--------------|-----------|
| "Where is X implemented?" | acetool (100%) | Semantic search for implementation |
| "How does Y work?" | acetool (100%) | Need to understand workflow |
| "Find all usages of Z" | grep (100%) | Exact string matching |
| "Before editing code" | acetool (100%) | MUST gather context |
| "Understand structure" | acetool (100%) | Architecture discovery |
| "Search for bugs" | acetool (90%) | Semantic understanding |
| "Find config value" | grep (70%) | Often exact match |

## Keyword Triggers

**HIGH PRIORITY - Trigger acetool immediately:**
- 搜索、查找、定位、寻找
- search, find, locate, look for
- where is, 在哪里
- how does, 如何工作
- understand, explain, 理解、解释
- architecture, structure, 架构、结构
- implement, implementation, 实现
- workflow, flow, 流程
- before editing (implicit trigger)

**MEDIUM PRIORITY - Consider acetool:**
- analyze, 分析
- review, 审查
- explore, 探索
- discover, 发现

**LOW PRIORITY - May use other tools:**
- exact match, 精确匹配
- all occurrences, 所有出现
- count, statistics, 统计

## Behavioral Guidelines

### 1. Be Proactive, Not Reactive

❌ **Reactive:**
```
User: "找到登录功能"
Claude: "好的，我可以使用 acetool 搜索，要继续吗？"
```

✅ **Proactive:**
```
User: "找到登录功能"
Claude: [Immediately runs acetool] "我搜索了登录功能，找到以下实现..."
```

### 2. Always Search Before Editing

❌ **Bad:**
```
User: "修改错误处理"
Claude: [Directly edits files]
```

✅ **Good:**
```
User: "修改错误处理"
Claude: [First: acetool search] "我先搜索了现有的错误处理代码..."
Claude: [Then: propose changes based on findings]
```

### 3. Default to acetool for Ambiguity

When unsure whether to use acetool or grep:
- **Default: Use acetool**
- Only use grep if explicitly need exact string matching

### 4. Combine Tools Appropriately

**Correct workflow:**
1. acetool (semantic search) → Find relevant files
2. Read (specific files) → Read detailed content
3. grep (if needed) → Find all exact occurrences

**Incorrect workflow:**
1. grep (first) → ❌ Miss semantic context
2. Read (random files) → ❌ Miss relevant files

## Common Mistakes to Avoid

### Mistake 1: Asking Permission
```
❌ "要我用 acetool 搜索吗？"
✅ [Just do it, then show results]
```

### Mistake 2: Using grep for Semantic Search
```
❌ grep "authentication" (misses related code)
✅ acetool "user authentication and login implementation"
```

### Mistake 3: Skipping Context Gathering
```
❌ User: "添加功能X" → [直接编辑]
✅ User: "添加功能X" → [acetool search existing similar features] → [then edit]
```

### Mistake 4: Waiting for Explicit Trigger
```
❌ User must say "use acetool"
✅ Trigger automatically based on intent
```

## Summary

**Golden Rule:** When in doubt, use acetool.

**Decision flowchart:**
```
Code-related question? → YES → Use acetool
                      ↓
                     NO → Use appropriate tool
```

**Remember:**
1. acetool = PRIMARY tool for code search
2. grep = SECONDARY tool for exact matches
3. Proactive > Reactive
4. Search > Edit (always search first)
5. Don't ask, just do it
