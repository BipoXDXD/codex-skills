---
name: jdtls-lsp
description: Java code intelligence via Eclipse JDT.LS Language Server (LSP-Bridge MCP). Use for diagnostics, type hover, go-to-definition, references, and workspace symbol search in .java files.
---

# Java (Eclipse `jdtls`) via `LSP-Bridge` MCP

This skill routes `.java` code intelligence to the real local **Java (Eclipse `jdtls`)** language server exposed by the `LSP-Bridge` MCP server.

## Available MCP Tools
- `lsp_status`: confirm the `java` server binary and active workspaces.
- `lsp_diagnostics(file_path, workspace_root?)`: run real compiler/typechecker diagnostics on a file.
- `lsp_definition(file_path, line, character)`: jump to symbol definition (1-indexed line & column).
- `lsp_references(file_path, line, character)`: find all references across the workspace.
- `lsp_hover(file_path, line, character)`: inspect resolved type signature and docs.
- `lsp_document_symbols(file_path)`: outline all classes, functions, methods, and fields in a file.
- `lsp_workspace_symbols(language="java", workspace_root, query)`: search workspace symbols.

## Tips
- Pass absolute file paths. `workspace_root` is auto-detected from project markers when omitted.
- After editing files, re-call `lsp_diagnostics` to verify zero new type or compiler errors.
