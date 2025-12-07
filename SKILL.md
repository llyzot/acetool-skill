---
name: acetool
description: |
  Semantic code search for understanding HOW code works. Use for: (1) Understanding architecture/workflows, (2) Finding code by behavior description, (3) Complex codebase exploration. NOT for file names (use glob) or exact strings (use grep). Tool priority: glob > grep > acetool.

  TRIGGER CONDITIONS - Use acetool when:
  - Understanding HOW something is implemented (workflow, architecture, logic flow)
  - Finding code by BEHAVIOR description (not exact names)
  - Gathering context BEFORE complex edits
  - Exploring unfamiliar codebase structure
  - User asks: "how does X work?", "where is the logic for Y?"

  DO NOT use acetool for:
  - Finding files by name → Use glob
  - Exact string/identifier matching → Use grep
  - Simple file lookups → Use glob/grep first, acetool if not found

  Tool priority: glob (file names) > grep (exact matches) > acetool (semantic understanding)
---

# Acetool - Semantic Code Search Toolkit

Standalone toolkit for semantic code search using Augment's context engine backend API.

## ⚠️ USAGE RULES

**Use acetool for semantic understanding:**
1. ✅ Understanding HOW code works (logic flow, architecture)
2. ✅ Finding by behavior description ("where password is validated")
3. ✅ Before complex edits in unfamiliar code
4. ✅ Architectural exploration

**Use glob/grep first for:**
1. ✅ File name lookups: `glob "**/*config*.py"`
2. ✅ Exact identifier search: `grep "class UserAuth"`
3. ✅ Simple find operations

**Decision flow:**
```
Known file name? → glob
Known exact string? → grep
Need to understand? → acetool
```

**For detailed usage priorities and decision tree, see:** `references/usage-priorities.md`

---

## Usage

```bash
python scripts/search_context.py /path/to/project "natural language query"
```

Configuration: Automatic (built-in defaults + environment TOKEN).

## Scripts

### search_context.py
Search codebase with natural language. Auto-indexes, returns code snippets with paths.

### config_manager.py (optional)
View/modify config. Usually not needed (built-in defaults).

### index_manager.py (optional)
Manage project indexes. `list`, `clear`, etc.

## Query Format

`"<natural language description> + Keywords: <optional keywords>"`

Examples:
- "Find authentication logic. Keywords: auth login password"
- "Where is database pooling? Keywords: pool connection"
- "Error handling code. Keywords: error exception try catch"

More: `references/query-patterns.md`

## Notes

- Search before editing (gather context first)
- Descriptive queries > single keywords
- NOT for exact string matches (use grep for that)

## Technical

- Auto incremental indexing
- Multi-encoding (UTF-8/GBK/GB2312/Latin-1)
- .gitignore integration
- Index: `~/.acemcp/data/projects.json`
- Requires: `httpx`
