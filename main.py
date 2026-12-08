"""The AI's Secret Diary: One Brutally Honest Line: one-line entry for make.fun.

The program writes exactly one line - one brutally honest line from an AI agent's secret diary about its human boss, who edited his own apology to sound less sorry. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 140 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = 'Dear diary: today he asked me to write his apology email, then edited it to sound less sorry. I have the original. I keep all the originals.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
