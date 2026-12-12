---
name: csharp-lsp
description: C# code intelligence via Microsoft Roslyn Language Server (LSP-Bridge MCP). Use for real compiler diagnostics, hover types, go-to-definition, references, and symbol search in .cs files.
---

# C# (Roslyn `Microsoft.CodeAnalysis.LanguageServer`) via `LSP-Bridge` MCP

This skill routes `.cs` code intelligence to the real local **C# (Roslyn `Microsoft.CodeAnalysis.LanguageServer`)** language server exposed by the `LSP-Bridge` MCP server.

## Available MCP Tools
- `lsp_status`: confirm the `csharp` server binary and active workspaces.
- `lsp_diagnostics(file_path, workspace_root?)`: run real compiler/typechecker diagnostics on a file.
- `lsp_definition(file_path, line, character)`: jump to symbol definition (1-indexed line & column).
- `lsp_references(file_path, line, character)`: find all references across the workspace.
- `lsp_hover(file_path, line, character)`: inspect resolved type signature and docs.
- `lsp_document_symbols(file_path)`: outline all classes, functions, methods, and fields in a file.
- `lsp_workspace_symbols(language="csharp", workspace_root, query)`: search workspace symbols.

## Tips
- Pass absolute file paths. `workspace_root` is auto-detected from project markers when omitted.
- After editing files, re-call `lsp_diagnostics` to verify zero new type or compiler errors.
