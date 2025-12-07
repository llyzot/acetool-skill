# Acetool Skill - 快速开始

## 配置

**配置API和 TOKEN**
位置 acetool\scripts\config_manager.py
```python
# 内置默认值
BASE_URL = 'xxxx'
TOKEN = 'xxxx'
```

## 极简安装（3 步）

### 1. 安装依赖

**方法 A：使用 requirements.txt（推荐）**：
```bash
pip install -r acetool/requirements.txt
```

**方法 B：手动安装**：
```bash
# 必需
pip install httpx

# 可选（推荐，用于 TOML 配置文件支持）
pip install toml
```

> **注意**：如果不安装 `toml`，配置文件解析会使用简单的 fallback 方式，功能不受影响。

### 2. 复制 skill 到 Claude Code

```bash
# Linux/Mac
cp -r acetool ~/.claude/skills/

# Windows
xcopy /E /I acetool %USERPROFILE%\.claude\skills\acetool
```

### 3. 配置 TOKEN（仅需这一步！）

**方法 A：环境变量（推荐）**

```bash
# Linux/Mac
export ACEMCP_TOKEN="your-token-here"

# Windows (PowerShell)
$env:ACEMCP_TOKEN="your-token-here"

# Windows (CMD)
set ACEMCP_TOKEN=your-token-here
```

**方法 B：配置文件**

```bash
python ~/.claude/skills/acetool/scripts/config_manager.py set TOKEN "your-token-here"
```

### 4. 验证（可选）

```bash
python ~/.claude/skills/acetool/scripts/config_manager.py validate
```

看到 `[OK] Token is valid` 即可。

## 依赖说明

| 依赖 | 版本要求 | 用途 | 是否必需 |
|------|----------|------|----------|
| `httpx` | 任意版本 | 异步 HTTP 请求，用于调用后端 API | ✅ 必需 |
| `toml` | 任意版本 | 解析 TOML 配置文件 | ⚠️ 可选（有 fallback） |

**安装所有依赖**：
```bash
pip install httpx toml
```

## 使用

在 Claude Code 中直接说：

```
"搜索这个项目的认证代码"
"查找数据库连接逻辑"
"理解 API 路由定义"
```

Claude 会自动调用 acetool 进行语义搜索。

## 配置优先级

```
1. 环境变量         (ACEMCP_BASE_URL, ACEMCP_TOKEN) ← 最高优先级
2. 配置文件         (~/.acemcp/settings.toml)
3. 内置默认值        (BASE_URL 已设置，TOKEN 需要配置) ← 最低优先级
```

## 完整文档

- **安装指南**: `../SKILL_INSTALLATION_GUIDE.md`
- **使用说明**: `SKILL.md`
- **查询模式**: `references/query-patterns.md`

## 内置配置详情

```python
DEFAULT_CONFIG = {
    'BASE_URL': 'https://d8.api.augmentcode.com/',  # ✅ 已配置
    'TOKEN': '',                                     # ⚠️  需要设置
    'BATCH_SIZE': 10,
    'MAX_LINES_PER_BLOB': 800,
    'TEXT_EXTENSIONS': ['.py', '.js', '.ts', ...],  # ✅ 已配置
    'EXCLUDE_PATTERNS': ['.venv', 'node_modules', ...],  # ✅ 已配置
}
```

## 如果需要修改 BASE_URL

```bash
# 方法 1：环境变量
export ACEMCP_BASE_URL="https://your-custom-api.com/"

# 方法 2：配置文件
python scripts/config_manager.py set BASE_URL "https://your-custom-api.com/"
```

## 查看当前配置

```bash
python ~/.claude/skills/acetool/scripts/config_manager.py show
```

输出：
```
Configuration file: /home/user/.acemcp/settings.toml

BASE_URL             = https://d8.api.augmentcode.com/
TOKEN                = your-tok...here
BATCH_SIZE           = 10
...
```

## 优势

✅ **无需手动配置 BASE_URL** - 已内置默认值
✅ **只需设置 TOKEN** - 一个配置即可使用
✅ **三种配置方式** - 环境变量、配置文件、内置默认
✅ **即装即用** - 复制 + 设置 TOKEN = 完成

## 故障排查

### TOKEN 未设置

```bash
# 设置 TOKEN
python scripts/config_manager.py set TOKEN "your-token"

# 或使用环境变量
export ACEMCP_TOKEN="your-token"
```

### 需要自定义 BASE_URL

```bash
python scripts/config_manager.py set BASE_URL "https://custom-api.com/"
```

### 查看有效配置

```bash
python scripts/config_manager.py show
```

## 总结

**之前需要：**
1. 安装 skill
2. 运行 `init` 创建配置文件
3. 手动编辑 `settings.toml` 设置 BASE_URL
4. 手动编辑 `settings.toml` 设置 TOKEN
5. 验证配置

**现在只需：**
1. 安装 skill
2. 设置 TOKEN（一行命令或环境变量）
3. 开始使用 ✨

BASE_URL 已经内置，开箱即用！
