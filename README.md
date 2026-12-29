# ambiguous-prompt-checker
Find vague words in AI instructions before you send them.
Words like "appropriately", "as needed", or 「適宜」 make AI output unpredictable.
This single-file Python tool flags them and suggests what to specify instead.

## Usage
python3 checker.py "your instruction text"
python3 checker.py --file instruction.txt

Exit code 1 means vague words were found.
