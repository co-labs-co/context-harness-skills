# ContextHarness Skills Repository

Central repository for curated [ContextHarness](https://github.com/cmtzco/context-harness) skills.

## What are Skills?

Skills extend agent capabilities with specialized knowledge, workflows, and tool integrations. They provide step-by-step guidance for specific tasks.

## Using Skills

### List Available Skills

```bash
context-harness skill list
```

### Install a Skill

```bash
context-harness skill install <skill-name>
```

Skills are installed to `.opencode/skill/<skill-name>/` in your project.

### View Skill Details

```bash
context-harness skill info <skill-name>
```

## Contributing Skills

### Extract a Local Skill

If you've created a skill locally in `.opencode/skill/<your-skill>/`, you can contribute it:

```bash
context-harness skill extract <your-skill>
```

This creates a pull request to add your skill to this repository.

### Skill Structure

Each skill must have:

```
skill/<skill-name>/
├── SKILL.md          # Required: Skill definition with YAML frontmatter
└── ...               # Optional: Additional files (templates, examples, etc.)
```

### SKILL.md Format

```markdown
---
name: skill-name
description: Brief description of what this skill does
version: 0.1.0
---

# Skill Name

Detailed instructions and guidance for the skill...
```

## Repository Structure

```
context-harness-skills/
├── skills.json       # Registry of all available skills
├── skill/            # Directory containing all skills
│   ├── skill-a/
│   │   └── SKILL.md
│   └── skill-b/
│       └── SKILL.md
└── README.md
```

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for how to contribute skills.

### Quick Start

1. Create a skill locally in `.opencode/skill/<your-skill>/`
2. Run `context-harness skill extract <your-skill>` to submit

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
