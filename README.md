# ambiguous-prompt-checker

Prompt linter: find vague words in AI instructions before you send them.

Words like "appropriately", "as needed", or 「適宜」 make AI output unpredictable.
This single-file Python tool flags them and suggests what to specify instead.

No dependencies.

## Usage

    python3 checker.py "your instruction text"

    python3 checker.py --file instruction.txt

Exit code 1 means vague words were found.

## Install

No dependencies. Python 3 only.

    git clone https://github.com/sunamon37/ambiguous-prompt-checker.git
    cd ambiguous-prompt-checker

## Examples

1. Vague instruction (flagged, exit code 1):

       python3 checker.py "Please fix it appropriately as needed"
       # flags "appropriately" and "as needed": specify what counts as fixed,
       # and the condition that triggers the fix.

2. Specific instruction (passes, exit code 0):

       python3 checker.py "Fix the login bug; done when the test suite passes"
       # OK: the target and the completion condition are both stated.

3. Check a whole instruction file before sending it:

       python3 checker.py --file instruction.txt
       # Lists every vague phrase with what to specify instead.

## AGENTS.md linter

`agents_md_checker.py` checks whether your AGENTS.md tells coding agents
what they need: setup commands, test commands, boundaries, style
conventions, and a definition of done. Missing sections make AI coding
agents guess.

    python3 agents_md_checker.py path/to/AGENTS.md

Exit code 1 means required sections are missing.

## Rewrite-by-audience checker （書き分け指示文チェッカー）

`rewrite_checker.py` diagnoses a rewrite instruction （書き分け） before you
send it: is the audience named, the purpose stated, length and tone fixed,
the facts that must survive listed, and the output format set? Each missing
piece is flagged with what to specify instead.

    python3 rewrite_checker.py "この文章を書き直して"
    # MISSING audience （読み手）: Name who will read the rewrite ...

    python3 rewrite_checker.py "初心者向けに、購入を促すため、300字以内で丁寧語に書き直し、価格と発売日はそのまま残し、見出し＋箇条書きの形式で出力して"
    # OK: audience, purpose, length, tone, must-keep facts, and format are all specified.

Exit code 1 means missing pieces were found.

## Example rule: confirmation boundaries

Work delegated to an AI agent often stalls in "waiting for confirmation"
because nobody wrote down where the agent may decide alone.
[examples/agents-md-confirmation-boundary.md](examples/agents-md-confirmation-boundary.md)
is a copy-paste AGENTS.md block that fixes that: a short ask-first list,
everything else defaults to action, and a blocker must name its boundary.
