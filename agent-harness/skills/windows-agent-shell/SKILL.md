---
name: windows-agent-shell
description: Probe Windows shell traps that break agents, covering quoting, paths, line endings, encoding, and argument passing, before trusting a command. Not for general Windows setup or app support.
---

# Windows agent shell

## Purpose

Find the Windows shell traps that break agent commands,
before they break real work.
Commands that run clean on Linux or macOS fail on Windows
for dull reasons: quoting, paths, line endings, encoding,
and how arguments reach the program.
Probe first. Trust after proof.

## When to use it

- An agent starts work on a Windows machine or a Windows shell.
- A command works elsewhere and fails, hangs, or mangles output here.
- Scripts move between Windows and other systems.
- Output looks right but files, diffs, or tests say otherwise.

## When not to use it

- General Windows setup, drivers, or app support.
- The failure is in the program logic, proven on every platform.
- You only need one known command. Run it, check it, move on.

## Know which shell you are in

Windows offers several shells and they disagree:

- PowerShell: its own quoting, variables, and error behaviour.
- Command Prompt: older rules, percent variables, weak quoting.
- Git Bash and similar: Unix habits over Windows paths.
- WSL: a Linux system beside Windows, with its own filesystem.

First probe: print the shell name and version, the working folder,
and which program a command name actually resolves to.
Never assume. The same typed command means different things per shell.

## The traps

### Quoting

- Each shell splits and strips quotes by its own rules.
- Nested quotes collapse. Arguments with spaces split in two.
- Empty arguments vanish in some paths, shifting every later value.
- Percent signs, carets, and backticks act as syntax, not text.

### Paths

- Backslash and forward slash both appear, and tools disagree.
- Drive letters, spaces in folder names, and long paths break scripts.
- Relative paths resolve against a working folder you may not expect.
- Case-insensitive filesystems hide name clashes until another system sees them.
- Reserved names and trailing dots or spaces fail in odd ways.

### Line endings

- Windows text files often end lines with CRLF. Unix expects LF.
- Scripts with the wrong endings fail with errors that name nothing useful.
- Diffs explode when endings flip across a whole file.
- Set the repo rule once, and check files that arrive from elsewhere.

### Encoding

- Consoles, files, and tools default to different encodings.
- Non-ASCII text turns to mojibake, or vanishes, or breaks parsing.
- A byte order mark at a file start can defeat a parser.
- Output captured by an agent may decode differently than it displayed.

### Argument passing

- Windows programs receive one command line string, then split it.
- Each program splits by its own rules. Results vary by tool.
- Wildcards expand in the shell on Unix, in the program on Windows, or never.
- Long command lines hit length limits and truncate or fail.
- Exit codes and error streams differ. Success can look like failure.

## Probe before trusting

Run small probes in the actual shell, on the actual machine:

1. Print shell, version, working folder, and resolved tool paths.
2. Echo an argument with spaces, quotes, and an empty argument.
   Check what the receiving program actually got.
3. Create, read back, and delete a file with a spaced path.
4. Write text with non-ASCII characters. Read it back. Compare bytes.
5. Check line endings on a script before running it.
6. Run a failing command. Confirm the exit code reaches you.
7. Capture output to a file. Confirm encoding and completeness.

Record probe results where future sessions will find them.
A probe result from another machine proves nothing here.

## Steps when a command breaks

1. Reproduce with the smallest command that still fails.
2. Print what the shell passed: arguments, folder, resolved program.
3. Change one variable: quoting, path form, shell, or encoding.
4. Compare against the probe results for this machine.
5. Fix at the cause: the script, the quoting, or the file format.
   Do not stack escapes until it happens to pass once.
6. Rerun the full task, not only the small case.
7. Record the trap and the fix for the next session.

## Output shape

- Shell and version, working folder, resolved tool paths.
- Probe results, pass or fail, with the actual output.
- Traps confirmed on this machine, each with its safe pattern.
- Fixes applied: script, quoting, endings, or encoding changes.
- Anything still unproven, named plainly.

## Quality bar

- Probes ran in the real shell, not a remembered one.
- Arguments with spaces and empty values survive the round trip.
- Non-ASCII text survives write, capture, and read back.
- Line endings match the repo rule, checked in the diff.
- Exit codes are read and acted on, never assumed.

## Traps

- Fixing quoting by trial until one run passes, then shipping it.
- Secrets in command lines, where process lists and logs expose them.
  Pass secrets through secure storage or environment set by the owner,
  never as typed arguments, and never print them in probe output.
- Deleting with a mangled path variable. Print the target first,
  confirm it, then delete. Irreversible steps pause for the owner.
- Assuming a Unix path works because it worked once in Git Bash.
- Editing files in a tool that silently flips endings or encoding.

## Stop and ask

Stop and ask the owner when:

- A fix needs admin rights, a policy change, or new software.
- A path or delete target cannot be confirmed exactly.
- A command needs a secret, payment, or one-time code.
- Probes disagree between shells and the choice changes the work.
