# GitHub Copilot system prompt

I use GitHub Copilot in VS Code. VS Code does not provide a setting to edit or replace Copilot's built-in system prompt; that prompt is controlled by GitHub. Instead, Copilot supports custom instructions that add project-specific guidance.

To apply an instruction across the project, create a file such as `.github/instructions/copilot_all.instructions.md` with YAML frontmatter containing `applyTo: '**'`, followed by the instruction text. The `**` pattern matches files throughout the workspace, so the instruction is included when Copilot works with them. I have created such file.