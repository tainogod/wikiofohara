# Build a First AI Assisted Project With Verifiable Behavior

*A local task tracker teaches scoped requirements, persistent data, and honest testing. This guide shows where a coding assistant helps and where you must verify.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![First project flow from brief through narrow implementation, persistence test, review, and commit](../media/diagrams/first-project-feature.svg)

*Figure 1. Build one inspectable slice before adding features. Credit: Wiki of Ohara Editorial. Provenance: original workflow based on Python Software Foundation (n.d.-a, n.d.-b) and Git Project (n.d.); no third-party artwork incorporated.*

An AI coding assistant can write a convincing program that has never run. A first project should therefore have behavior you can observe and test without trusting its summary. A local command-line task tracker is suitable because it has input validation, stable identifiers, persistent state, and clear failure cases.

The example uses Python 3, the standard-library `sqlite3` module, and Git. The assistant may be a supported coding tool of your choice, opened according to that tool's current documentation. Commands shown here are terminal or Python commands, not messages to a chat product. The project does not require accounts, cloud services, or an external package.

This article defines the brief, data contract, implementation loop, verification, and handoff. It does not provide a complete application or claim that one was built. The schema and insertion example were checked with the local Python and SQLite runtime identified in the metadata; a full task tracker still requires implementation and tests.

## Define a small task and acceptance criteria

Start by writing a brief for one user and four actions: add, list, complete, and delete a task. The data must survive process restart. A task has a stable ID, text, completion state, and creation time. The first version has no synchronization or sharing, which keeps authorization and conflict handling outside scope.

Acceptance criteria should be observable. Adding a task makes it appear in the list; restarting preserves it; completion changes only the selected ID; deletion removes only that ID. Empty or whitespace-only text is rejected, and a nonexistent ID produces a clear result. These checks give the assistant and the human reviewer the same definition of done.

Use the [project brief template](../templates/project-brief.md) to record the user, commands, data, errors, and out-of-scope features. A feature request should change the brief before it changes code. If an assistant proposes a web framework or hosted database, ask which requirement needs it. Extra components create new installation, data, and recovery paths without improving a basic local tracker.

Create the repository and README before code generation. Record the Python and Git versions, the intended run command, and the test command when known. Git commits capture snapshots that make later changes inspectable (Git Project, n.d.). The exact commands and observed results belong in the project record, not in a claim that every reader's environment is identical.

## Specify the SQLite contract before generating commands

The database schema defines what may be stored. SQLite's `INTEGER PRIMARY KEY` provides a stable row identifier in an ordinary rowid table, while `NOT NULL` and `CHECK` constraints reject specified invalid values (SQLite, n.d.). Application validation should give a helpful error before a database failure; constraints remain a second line of defense. A display position should not be used as an identifier because sorting changes it.

A minimal table can be created with this SQL. The `created_at` value is supplied by application code as a documented UTC string. The `completed` field uses integers 0 and 1 because that representation is explicit in the schema. This SQL is an example contract, not an entire persistence layer.

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY,
    text TEXT NOT NULL CHECK (length(trim(text)) > 0),
    completed INTEGER NOT NULL DEFAULT 0 CHECK (completed IN (0, 1)),
    created_at TEXT NOT NULL
);
```

Use parameter binding for user-supplied values. Python's `sqlite3` documentation recommends placeholders so data is passed separately from SQL syntax (Python Software Foundation, n.d.-a). The example below assumes that `connection`, `task_text`, and `created_at_utc` have already been defined. Commit the transaction and close the connection according to the application's chosen transaction policy.

```python
connection.execute(
    "INSERT INTO tasks (text, created_at) VALUES (?, ?)",
    (task_text, created_at_utc),
)
```

![Task data contract showing input validation, parameter binding, database constraints, and stable ID](../media/diagrams/first-project-data.svg)

*Figure 2. Input validation and database constraints enforce different parts of the contract. Credit: Wiki of Ohara Editorial. Provenance: original schematic based on the checked SQLite and Python documentation; no running application is depicted.*

## Ask an assistant for one working slice

Give the coding assistant the brief and ask it to inspect the current repository before proposing files. Request the smallest add-and-list implementation using Python standard-library modules and the SQLite contract above. Ask for the exact run and test commands, named files, and a persistence test. A statement that the assistant “completed” the feature is a claim until the code and results are inspected.

Review its plan before accepting changes. Check whether it adds dependencies, chooses a database path, handles transactions, and keeps local data out of Git. Ask how an empty task and a nonexistent ID are handled. A program that stores tasks in a Python list does not satisfy restart persistence, even if its output looks correct in one session.

Build and verify add-and-list first. Run the program in a terminal, add a task, stop it, restart it, and list tasks again. Locate the database file and confirm it is the expected one. Then add completion and deletion by stable ID in separate slices. Commit a working state between slices so a regression can be isolated.

When a generated function is unclear, ask the assistant to explain or simplify it, then verify the result in code. Read every file that will be committed. In particular, confirm user text never becomes shell code and SQL values are bound as parameters. The assistant's explanation may help you inspect the implementation, but it is not an independent test.

## Test behavior and inspect the repository state

Use `unittest` or another explicitly chosen runner to exercise the actual data operations. Python's `unittest` documentation provides discovery and assertion facilities (Python Software Foundation, n.d.-b). Create a temporary database for each test or test group so running tests cannot overwrite personal tasks. Assertions should inspect stored state, not merely call a function.

Cover a successful add, restart persistence, completion, deletion, whitespace-only input, Unicode, long text, and nonexistent IDs. Repeat completion to define whether it is idempotent; repeat deletion to define the error behavior. Test the path a user invokes as well as internal functions when practical. A test passing in an isolated helper does not prove the command-line interface calls that helper correctly.

Run the README's instructions from a clean checkout. Check `git status` and `git diff` before committing, and use `.gitignore` for a local task database. Do not assume a database is safe to publish because its filename looks harmless. Git's status and diff commands expose tracked, modified, and untracked changes for review (Git Project, n.d.).

Record the exact interpreter, SQLite library version, commands, exit status, and unexpected behavior when you actually run the project. A test list written in advance is a plan, not evidence that the application passed. The small schema and parameterized insertion shown in this article were exercised independently; no full application, restart test, or user interface was exercised for this revision.

![Verification map separating a proposed test, local run, recorded result, and unresolved behavior](../media/diagrams/first-project-verification.svg)

*Figure 3. A claim of completion needs an observed result and a known environment. Credit: Wiki of Ohara Editorial. Provenance: original verification schematic; it does not imply that a complete tracker was tested.*

## Review failure handling before extending the project

A user-facing command should explain errors without losing stored data. If an insertion fails, the transaction policy must leave the database in a consistent state. A delete operation should target one ID and report when no row matched. An invalid task should fail before or at the schema constraint, never become an empty record that later tests mistake for valid work.

Keep the scope local until the basic contract works. Adding a web interface introduces authentication, request handling, and deployment concerns; cloud storage introduces account and data-handling choices. Those may be useful later, but they should follow new acceptance criteria and a working baseline. A small reliable command-line program is a sound foundation for an extension.

Use the final review to separate what was observed from what remains uncertain. The README can list tests run, the environment, known failures, and a next improvement. A reviewer should be able to reproduce one representative path without a private conversation with the author. That is stronger evidence than a polished screenshot of an unverified run.

The same working loop applies to AI agents and larger systems: define a narrow action, implement one slice, test the boundary, inspect the change, and preserve evidence. The [working loop](working-loop.md) article expands that process. Do not give a coding assistant broad repository or external tool permissions merely because the first local script behaved well.

## What's Next?

Create the brief and a repository with a README, then implement only add-and-list. Run the program yourself, restart it, and capture the observed database state. Add completion and deletion only after the first slice passes its acceptance criteria.

This article's code examples were checked in an isolated local Python and SQLite environment, as recorded separately in metadata. They are not a claim that a complete tracker or assistant workflow was tested. Preserve that distinction in your own project notes and update the brief when you extend the scope.

## Related Articles

- [The working loop](working-loop.md)
- [Python](../tools/python.md)
- [Git](../tools/git.md)

## Sources and References

Git Project. (n.d.). *Recording changes to the repository*. https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository

Python Software Foundation. (n.d.-a). *sqlite3—DB-API 2.0 interface for SQLite databases*. https://docs.python.org/3/library/sqlite3.html

Python Software Foundation. (n.d.-b). *unittest—Unit testing framework*. https://docs.python.org/3/library/unittest.html

SQLite. (n.d.). *CREATE TABLE*. https://www.sqlite.org/lang_createtable.html

## About the Author

Wiki of Ohara Editorial is the editorial byline recorded for this revision. No individual author identity or professional credentials were established from the available page and repository history. Independent technical and visual review remains pending.
