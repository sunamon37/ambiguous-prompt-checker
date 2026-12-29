# ambiguous-prompt-checker

Prompt linter: find vague words in AI instructions before you send them.
Words like "appropriately", "as needed", or 「適宜」 make AI output unpredictable.
This single-file Python tool flags them and suggests what to specify instead.
No dependencies.

## Usage

    python3 checker.py "your instruction text"
    python3 checker.py --file instruction.txt

Exit code 1 means vague words were found.

## AGENTS.md linter

`agents_md_checker.py` checks whether your AGENTS.md tells coding agents
what they need: setup commands, test commands, boundaries, style
conventions, and a definition of done. Missing sections make AI coding
agents guess.

    python3 agents_md_checker.py path/to/AGENTS.md

Exit code 1 means required sections are missing.
