# Contributing to ContextHarness Skills

Thank you for your interest in contributing to the ContextHarness Skills repository! This document provides guidelines for contributing skills that help AI agents perform specialized tasks.

## Table of Contents

- [Getting Started](#getting-started)
- [Creating a Skill](#creating-a-skill)
- [Skill Guidelines](#skill-guidelines)
- [Submitting Your Skill](#submitting-your-skill)
- [Review Process](#review-process)


## Getting Started

### Prerequisites

- [ContextHarness CLI](https://github.com/co-labs-co/context-harness) installed
- Familiarity with the domain your skill covers
- Understanding of AI agent workflows

### Fork and Clone

1. Fork this repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR-USERNAME/context-harness-skills.git
   cd context-harness-skills
   ```

## Creating a Skill

### Method 1: Extract from Local Development

If you've developed a skill locally while working on a project:

```bash
# In your project directory
ch skill extract <skill-name>
```

This generates a properly formatted skill ready for contribution.

### Method 2: Create from Scratch

1. Create the skill directory structure:
   ```
   skill/<skill-name>/
   └── SKILL.md
   ```

2. Use the required YAML frontmatter in `SKILL.md`:
   ```markdown
   ---
   name: skill-name
   description: Brief description of what this skill does
   version: 0.1.0
   author: your-github-username
   tags:
     - relevant-tag
     - another-tag
   ---
   
   # Skill Name
   
   ## Overview
   Detailed description of the skill's purpose...
   
   ## When to Use
   Describe scenarios when this skill should be invoked...
   
   ## Instructions
   Step-by-step guidance for the agent...
   
   ## Examples
   Code examples and usage patterns...
   ```

## Skill Guidelines

### Quality Standards

- **Clear Purpose**: Each skill should have a well-defined, specific purpose
- **Actionable Instructions**: Provide step-by-step guidance an AI agent can follow
- **Real Examples**: Include working code examples where applicable
- **Error Handling**: Document common pitfalls and how to handle them

### Naming Conventions

- Use lowercase with hyphens: `react-forms`, `fastapi-crud`
- Be descriptive but concise
- Avoid generic names like `utils` or `helpers`

### Content Guidelines

- Write in clear, technical English
- Use markdown formatting for readability
- Include code blocks with appropriate language tags
- Document prerequisites and dependencies
- Avoid including sensitive data, API keys, or credentials

### What Makes a Good Skill

✅ **Do**:
- Focus on a specific domain or task
- Provide concrete, testable instructions
- Include error handling guidance
- Reference official documentation
- Use consistent formatting

❌ **Don't**:
- Create overly broad or generic skills
- Include hardcoded credentials or secrets
- Copy content without attribution
- Duplicate existing skills without significant improvements

## Submitting Your Skill

### 1. Create a Feature Branch

```bash
git checkout -b skill/your-skill-name
```

### 2. Add Your Skill

Place your skill in `skill/<skill-name>/SKILL.md`

### 3. Test Locally

Install and test your skill:
```bash
ch skill install your-skill-name --local
```

### 4. Commit Your Changes

Use conventional commit format:
```bash
git add skill/your-skill-name/
git commit -m "feat(skill): add your-skill-name"
```

### 5. Push and Create PR

```bash
git push origin skill/your-skill-name
```

Then create a Pull Request on GitHub.

## Review Process

### Automated Checks

Your PR will automatically:
1. Validate skill structure (YAML frontmatter, required fields)
2. Check for formatting issues
3. Verify no sensitive data patterns

### Manual Review

Maintainers will review:
1. **Quality**: Is the skill well-written and useful?
2. **Uniqueness**: Does it provide value not covered by existing skills?
3. **Accuracy**: Are the instructions correct and up-to-date?
4. **Safety**: Does it avoid any security concerns?

### Feedback

- Reviewers may request changes
- Address feedback in additional commits
- Ask questions if anything is unclear

### Merge

Once approved:
1. Your PR will be merged to `main`
2. `skills.json` is automatically updated
3. A new release is created via semantic-release
4. Your skill becomes available via `ch skill install`

## Updating Existing Skills

To update a skill you've contributed:

1. Create a new branch
2. Make your changes
3. Increment the version in frontmatter
4. Submit a PR with `fix(skill):` or `feat(skill):` prefix

## Questions?

- Open an [issue](https://github.com/co-labs-co/context-harness-skills/issues) for questions
- Join discussions in existing issues
- Check the [ContextHarness documentation](https://co-labs-co.github.io/context-harness/)

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).
