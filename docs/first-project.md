# Your first project

> **Last updated:** 2026-11-29 11:08 UTC · **Status:** Practical article · **Subject:** AI-assisted software development

This project uses **Python 3**, its built-in **sqlite3** module, and **Git**. A coding assistant can be **Codex**, **Claude Code**, or **Gemini CLI**; install and sign in through that product's current documentation. The commands in this article run in a terminal and are not ChatGPT, Claude, or Gemini chat commands. The goal is a local command-line task tracker whose behavior you can verify yourself. It has visible state, persistence, input validation, and enough failure cases to teach a disciplined working loop.

Choose a project you can finish and verify in one sitting. A local task tracker is a useful example: add tasks, mark them complete, and keep them after a restart.

## 1. Write the brief

Copy the [project brief template](../templates/project-brief.md). For the task tracker, specify one user, four required actions (add, complete, delete, persist), and a clear limit: no accounts or sharing.

Write acceptance criteria before any code is generated. A task can be added, appears in a list, survives a process restart, can be marked complete by stable ID, and can be deleted without affecting another task. Empty or whitespace-only text should be rejected. A nonexistent ID should produce a clear error. The first version needs no web server, external package, or cloud database. If an assistant proposes one, ask what requirement makes it necessary.

Install Python 3 from the official distribution or an approved package source. Verify `python --version` or the Windows launcher with `py --version`. Install Git and verify `git --version`. Create an empty project directory, run `git init`, and add a README with the goal and run command. The [Python](../tools/python.md) and [Git](../tools/git.md) pages cover these tools in detail. Commit the brief before code generation so you have a baseline.

## 2. Ask for a plan

Give the brief to your coding assistant. Ask it to inspect the current folder, propose the smallest implementation, name any dependencies, and describe how to run and verify the app.

Open the selected assistant in the project directory using **its own** documentation. Give it a specific instruction: “Using Python 3 standard-library modules, implement add and list in this repository. Use SQLite through `sqlite3` with parameterized queries. Name each file you create, show the exact run command, and add a test for persistence.” This names the language, storage interface, scope, and evidence. Review the proposed files and commands before accepting the implementation. A response that says “done” is a claim, not a test result.

## 3. Build one slice

### Database contract

Before implementing commands, define the record shape. A minimal SQLite schema is:

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    text TEXT NOT NULL CHECK (length(trim(text)) > 0),
    completed INTEGER NOT NULL DEFAULT 0 CHECK (completed IN (0, 1)),
    created_at TEXT NOT NULL
);
```

The application should supply `created_at` in a consistent UTC format and document that choice. SQLite does not have a dedicated Boolean storage class here, so the `completed` column uses 0 and 1 with a check constraint. The application should also validate input before opening a transaction; database constraints are a second line of defense. A proposed `DELETE` command must target a specific `id`, and the program should report when no row matched.

For example, the Python `sqlite3` call to add a task should use placeholders:

```python
connection.execute(
    "INSERT INTO tasks (text, created_at) VALUES (?, ?)",
    (task_text, created_at_utc),
)
```

The tuple supplies values separately from SQL syntax. Ask the coding assistant to show where the transaction commits and what happens when an insertion fails. If it claims to implement persistence by writing a Python list to a source file, that does not satisfy the SQLite requirement.

First add and display a task. Run the app yourself. Add persistence, completion, and deletion in separate steps. Small working slices are easier to debug.

Run the application in a terminal, add a task, exit, restart, and list tasks. Locate the SQLite database file and confirm that the program used the expected path. Put a working database in `.gitignore` when it contains local data. Keep a fixture or setup routine under version control for tests. Commit the working add-and-list slice, then add completion and deletion by stable task ID. Display position is a poor identifier because sorting or filtering can change it.

Use Python's **unittest** module or another explicitly selected test runner. Create a temporary database in tests so they cannot overwrite the working one. Verify the database state after each operation. Test empty text, whitespace-only text, long text, Unicode, nonexistent IDs, repeated completion, and restart persistence. A test that only calls a function without asserting state provides little evidence. Run the tests yourself and inspect the exit status.

## 4. Check the result

Try an empty task, a long task, a restart, and a delete. Confirm behavior in the actual app, not only the assistant's summary. Save a working version in Git before the next significant change.

Read each generated file. Check that database connections close, SQL uses parameters for user-supplied values, errors are visible, and task text is never sent to a shell. Review `git status` and `git diff` before committing so you do not add a local database, credentials, or temporary files. Reproduce the README's run and test commands in a clean directory or clone. If you cannot explain a function, ask the assistant to explain or simplify it before building more features.

Document what was verified and what remains untested. For a later feature, add a new acceptance criterion and build another small slice. A maintained, working command-line program is a sound starting point for a web interface; a larger scaffold that has never run is not.

## References

Git Project. (n.d.). *Git documentation*. Retrieved November 29, 2026, from https://git-scm.com/doc

Python Software Foundation. (n.d.). *sqlite3: DB-API 2.0 interface for SQLite databases*. Retrieved November 29, 2026, from https://docs.python.org/3/library/sqlite3.html

Python Software Foundation. (n.d.). *unittest: Unit testing framework*. Retrieved November 29, 2026, from https://docs.python.org/3/library/unittest.html

[← Home](../README.md) · [Next: The working loop →](working-loop.md)
