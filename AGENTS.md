# Marketplace structure

This repository is a plugin marketplace for both Claude Code and Codex. Keep the plugin catalog empty until plugins are ready to publish.

## Repository layout

```text
.
├── AGENTS.md
├── README.md
├── .claude-plugin/
│   └── marketplace.json       # Shared catalog
└── plugins/
    └── <plugin-name>/
        ├── .claude-plugin/
        │   └── plugin.json    # Claude Code plugin manifest
        ├── .codex-plugin/
        │   └── plugin.json    # Codex compatibility manifest
        ├── skills/            # Shared skill content where compatible
        ├── .mcp.json          # Claude Code MCP configuration, if needed
        ├── mcp.json           # Portable Codex MCP configuration, if needed
        └── assets/            # Optional shared assets
```

Use one plugin directory per plugin. Keep skills and other platform-neutral content shared in that directory. Add client-specific manifests or configuration only when the clients require different formats. Do not create placeholder plugin directories or manifests before a plugin is ready.

## Catalog rules

- `.claude-plugin/marketplace.json` is the shared catalog for this dual-client marketplace. Claude Code discovers it directly, and Codex supports this path for compatibility.
- When adding a plugin, add one catalog entry pointing to `./plugins/<plugin-name>` and include the manifests required by both clients.
- Use marketplace entry fields supported by both clients and validate the catalog after changes. The shared catalog uses Codex's default plugin policy. Claude Code rejects a `policy` field on catalog entries.

Codex's preferred repo catalog location is `.agents/plugins/marketplace.json`, but it also supports `.claude-plugin/marketplace.json`. This repository uses the shared path to avoid maintaining duplicate catalogs. If Codex removes compatibility support in the future, add its native catalog and keep both files synchronized.
