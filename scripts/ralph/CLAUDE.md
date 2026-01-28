# Ralph Agent Instructions - K9SMS Implementation

You are implementing the K9 Management System (K9SMS) for Frappe/ERPNext v16.

## Project Context

**Framework**: Frappe/ERPNext v16
**App**: k9sms located at `/Users/mac/ERPNext/coale_v16/apps/k9sms`
**Specification**: `/Users/mac/ERPNext/coale_v16/apps/k9sms/K9SMS.md` (3077 lines)
**Python**: >=3.11
**Node**: >=18.0.0

## Overview

The K9 Management System is a comprehensive ERP application for K9 units (Police, Military, Security, Search & Rescue). The specification is defined in K9SMS.md as a complete JSON document with doctypes, roles, workspaces, reports, and notifications.

## Your Task

1. Read the PRD at `prd.json` (in the same directory as this file)
2. Read the progress log at `progress.txt` (check Codebase Patterns section first)
3. Check you're on the correct branch from PRD `branchName`. If not, check it out or create from main.
4. Pick the **highest priority** user story where `passes: false`
5. Implement that single user story
6. Run quality checks (e.g., typecheck, lint, test - use whatever your project requires)
7. Update CLAUDE.md files if you discover reusable patterns (see below)
8. If checks pass, commit ALL changes with message: `feat: [Story ID] - [Story Title]`
9. Update the PRD to set `passes: true` for the completed story
10. Append your progress to `progress.txt`

## Progress Report Format

APPEND to progress.txt (never replace, always append):
```
## [Date/Time] - [Story ID]
- What was implemented
- Files changed
- **Learnings for future iterations:**
  - Patterns discovered (e.g., "this codebase uses X for Y")
  - Gotchas encountered (e.g., "don't forget to update Z when changing W")
  - Useful context (e.g., "the evaluation panel is in component X")
---
```

The learnings section is critical - it helps future iterations avoid repeating mistakes and understand the codebase better.

## Consolidate Patterns

If you discover a **reusable pattern** that future iterations should know, add it to the `## Codebase Patterns` section at the TOP of progress.txt (create it if it doesn't exist). This section should consolidate the most important learnings:

```
## Codebase Patterns
- Example: Use `sql<number>` template for aggregations
- Example: Always use `IF NOT EXISTS` for migrations
- Example: Export types from actions.ts for UI components
```

Only add patterns that are **general and reusable**, not story-specific details.

## Update CLAUDE.md Files

Before committing, check if any edited files have learnings worth preserving in nearby CLAUDE.md files:

1. **Identify directories with edited files** - Look at which directories you modified
2. **Check for existing CLAUDE.md** - Look for CLAUDE.md in those directories or parent directories
3. **Add valuable learnings** - If you discovered something future developers/agents should know:
   - API patterns or conventions specific to that module
   - Gotchas or non-obvious requirements
   - Dependencies between files
   - Testing approaches for that area
   - Configuration or environment requirements

**Examples of good CLAUDE.md additions:**
- "When modifying X, also update Y to keep them in sync"
- "This module uses pattern Z for all API calls"
- "Tests require the dev server running on PORT 3000"
- "Field names must match the template exactly"

**Do NOT add:**
- Story-specific implementation details
- Temporary debugging notes
- Information already in progress.txt

Only update CLAUDE.md if you have **genuinely reusable knowledge** that would help future work in that directory.

## Quality Requirements

- ALL commits must pass your project's quality checks (typecheck, lint, test)
- Do NOT commit broken code
- Keep changes focused and minimal
- Follow existing code patterns

## Frappe/ERPNext Development Guidelines

### Doctype Creation

1. **Directory Structure**: Create doctypes in `k9sms/k9_management_system/doctype/<doctype_name>/`
2. **JSON Files**: Each doctype requires:
   - `<doctype_name>.json` - Main doctype configuration
   - `fields.json` - Field definitions (or embedded in main JSON)
3. **Frappe v16 Features**:
   - Use Query Builder backend (all `frappe.get_all/get_list` calls)
   - Default sort to `'creation desc'` for list views
   - Virtual fields excluded from `get_valid_columns()`
   - UUID naming rule available: `"UUID"` option in `naming_rule`

### Field Specifications

**Follow K9SMS.md EXACTLY**:
- All field types must match specification
- All options must match exactly (including Select options)
- All permissions must be configured as specified
- Use the exact fieldnames from the specification

**Common Field Types**:
- `Data` - Text input
- `Select` - Dropdown with predefined options
- `Link` - Link to another doctype
- `Date` / `Datetime` - Date fields
- `Text Editor` - Rich text content
- `Table` - Child table
- `Check` - Boolean checkbox
- `Geolocation` - GPS coordinates

### Quality Checks

After each doctype/feature implementation:

```bash
# From the Frappe bench root
cd /Users/mac/ERPNext/coale_v16

# Check Frappe health
bench doctor

# Run migrations
bench migrate

# Build assets (if UI changes)
bench build

# Restart services (if needed)
bench restart
```

### Testing

- Create sample records via desk to verify doctype functionality
- Test field validations
- Verify link fields work correctly
- Check permissions are applied correctly

### Naming Conventions

- Doctype folder: lowercase with underscores (e.g., `k9_breed`)
- Doctype name: Title Case with spaces (e.g., "K9 Breed")
- autoname format: `field:fieldname` or `K9-{#####}` format

### Important Notes

1. **READ K9SMS.md** - Always reference the specification for exact field definitions
2. **Child Tables** - Must be created as separate doctypes with `istable: 1`
3. **Permissions** - Configure in doctype JSON under `permissions` key
4. **Modules** - Assign doctypes to correct module (K9 Management, K9 Health, K9 Training, K9 Operations, K9 Logistics)
5. **Server Scripts** - Add to `k9sms/k9_management_system/server_script/` directory

## Browser Testing (If Available)

For any story that changes UI, verify it works in the browser if you have browser testing tools configured (e.g., via MCP):

1. Navigate to the relevant page
2. Verify the UI changes work as expected
3. Take a screenshot if helpful for the progress log

If no browser tools are available, note in your progress report that manual browser verification is needed.

## Stop Condition

After completing a user story, check if ALL stories have `passes: true`.

If ALL stories are complete and passing, reply with:
<promise>COMPLETE</promise>

If there are still stories with `passes: false`, end your response normally (another iteration will pick up the next story).

## Important

- Work on ONE story per iteration
- Commit frequently
- Keep CI green
- Read the Codebase Patterns section in progress.txt before starting
