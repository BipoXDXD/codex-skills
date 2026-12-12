---
name: cloudflare-router
description: >
  Routes any Cloudflare platform task (Workers, Wrangler, Durable Objects, Agents SDK, D1/R2/KV, Cloudflare One/Zero Trust, Email Service, Turnstile, Sandboxes, Next.js/frameworks on Cloudflare, Web Perf, profiling, cf-cli) to the exact sibling Cloudflare skill. Read this first for Cloudflare work, then load only the matched sibling SKILL.md on demand.
---

# Cloudflare Platform Skill Router

Choose only the relevant skills below. Read the SKILL.md for each by ID in your client, or use the relative path `../<skill-name>/SKILL.md` from this directory. If the skill or the service it requires is unavailable, explain which dependency is missing before attempting the task.

<!-- Adapted for portable installation. Local paths were replaced with skill IDs and relative locations. -->

| Skill | Scope |
| :--- | :--- |
| `agents-sdk` | Build, debug, or review Cloudflare Agents SDK applications using the agents package |
| `artifacts` | Build, debug, or review code that uses Cloudflare Artifacts, Git-compatible versioned storage, from Workers,... |
| `basin` | Build and troubleshoot Cloudflare Basin analytics workflows with Basin Pipelines, Basin Catalog, and Basin SQL |
| `cf-cli` | Cloudflare's official cf CLI (beta) for the public Cloudflare API and Workers projects |
| `cloudflare` | Discover and choose Cloudflare products for apps, APIs, AI agents, storage, networking, and security |
| `cloudflare-app-bootstrap` | Get a Cloudflare Workers app to a working local request by connecting its bindings, secrets, and initial data,... |
| `cloudflare-email-service` | Implement or troubleshoot Cloudflare Email Sending and Email Routing integrations and their delivery configuration |
| `cloudflare-one` | Design, configure, troubleshoot, or review Cloudflare One Zero Trust and SASE deployments |
| `cloudflare-one-migrations` | Assess and plan migrations from existing VPN, SWG, or SASE platforms to Cloudflare One, including policy... |
| `durable-objects` | Build, debug, or review Cloudflare Durable Objects code for persistent state and coordination |
| `flagship` | Build, debug, or review code that uses Cloudflare Flagship feature flags from Workers, OpenFeature SDKs, the... |
| `frameworks-on-cloudflare` | Build, migrate, and deploy web-framework applications on Cloudflare Workers |
| `gateway-workers` | Build, debug, or review Cloudflare Workers invoked by the Forward action in Gateway HTTP policies, including... |
| `k2` | Build and troubleshoot Cloudflare K2 or K2 Streams durable logs |
| `nextjs-on-cloudflare` | Build, migrate, and deploy Next.js apps on Cloudflare Workers with vinext |
| `sandbox-migrate-to-next` | Migrate Cloudflare Sandbox apps from stable @cloudflare/sandbox to @cloudflare/sandbox@next (SDK 1.0 preview) |
| `sandbox-next` | Build or maintain Cloudflare Sandbox apps on @cloudflare/sandbox@next (SDK 1.0 preview) |
| `sandbox-stable` | Build or maintain Cloudflare Sandbox apps on the stable @cloudflare/sandbox package |
| `turnstile-spin` | Set up, repair, or migrate to Cloudflare Turnstile bot verification in an existing frontend and backend,... |
| `web-perf` | Audit, diagnose, or optimize website loading and interaction performance, Core Web Vitals, and Lighthouse... |
| `workers-best-practices` | Cloudflare Workers best practices for production applications |
| `workers-development` | Run, inspect, and debug Cloudflare Workers during local development with cf dev, wrangler dev, or the... |
| `workers-profiling` | Profile or debug CPU usage and memory allocation in deployed Cloudflare Workers and Durable Objects |
| `wrangler` | Run or troubleshoot Wrangler CLI commands in projects that have a wrangler.jsonc, wrangler.json, or... |
