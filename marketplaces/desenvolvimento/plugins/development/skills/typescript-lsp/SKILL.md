---
name: typescript-lsp
description: TypeScript and JavaScript code intelligence via typescript-language-server (LSP-Bridge MCP). Use for type diagnostics, hover types, definitions, references, and symbols in .ts/.tsx/.js/.jsx files.
---

# TypeScript/JavaScript (`typescript-language-server`) via `LSP-Bridge` MCP

This skill routes `.ts`, `.tsx`, `.js`, `.jsx` code intelligence to the real local **TypeScript/JavaScript (`typescript-language-server`)** language server exposed by the `LSP-Bridge` MCP server.

## Available MCP Tools
- `lsp_status`: confirm the `typescript` server binary and active workspaces.
- `lsp_diagnostics(file_path, workspace_root?)`: run real compiler/typechecker diagnostics on a file.
- `lsp_definition(file_path, line, character)`: jump to symbol definition (1-indexed line & column).
- `lsp_references(file_path, line, character)`: find all references across the workspace.
- `lsp_hover(file_path, line, character)`: inspect resolved type signature and docs.
- `lsp_document_symbols(file_path)`: outline all classes, functions, methods, and fields in a file.
- `lsp_workspace_symbols(language="typescript", workspace_root, query)`: search workspace symbols.

## Tips
- Pass absolute file paths. `workspace_root` is auto-detected from project markers when omitted.
- After editing files, re-call `lsp_diagnostics` to verify zero new type or compiler errors.
