# Python (CPython)

> **Last updated:** 2026-11-29 08:23 UTC

> **Sources checked:** 2026-11-28 · **Workflow tested:** CPython 3.15.2, Windows PowerShell · **Independent review:** Pending

CPython is the reference implementation of the Python language. Use it for operations scripts, data processing, tests, and AI application code. This entry covers the interpreter and standard library. Packages, hosted notebooks, and enterprise distributions have separate release and support policies.

## Cost, license, and installation

CPython is free and open source. Review the Python Software Foundation license and included notices when redistributing a build. Obtain Python from the official downloads page or your approved package provider. Check the release lifecycle and select an interpreter version supported by your project and its dependencies (Python Software Foundation, n.d.-a, n.d.-b).

Run `python --version` in Windows PowerShell. On macOS and Linux the executable is commonly `python3`. Use the same executable to create the environment. If more than one Python is installed, locate the one you are using with `python -c "import sys; print(sys.executable)"`.

## Basic usage: test a JSON configuration check

1. In a new project directory, create an isolated environment. Call its interpreter directly so the workflow does not depend on shell activation. The exercise uses only the standard library (Python Software Foundation, n.d.-e).

   ```powershell
   python -m venv --without-pip .venv
   ./.venv/Scripts/python.exe --version
   ```

   On macOS or Linux, use `python3 -m venv --without-pip .venv` and replace the Windows interpreter path in the remaining steps with `./.venv/bin/python`.

2. Save this as `test_config.py`. The check rejects missing values, booleans, and timeouts outside the range. The exact type check matters because Python treats `bool` as a subclass of `int`.

   ```python
   import json
   import unittest


   def read_timeout(raw_config):
       config = json.loads(raw_config)
       if not isinstance(config, dict):
           raise ValueError("configuration must be an object")
       timeout = config.get("timeout_seconds")
       if type(timeout) is not int or not 1 <= timeout <= 60:
           raise ValueError("timeout_seconds must be an integer from 1 to 60")
       return timeout


   class ConfigTests(unittest.TestCase):
       def test_accepts_an_integer_timeout(self):
           self.assertEqual(read_timeout('{"timeout_seconds": 15}'), 15)

       def test_rejects_invalid_values(self):
           for raw in ('{}', '{"timeout_seconds": true}', '{"timeout_seconds": 61}', '[]'):
               with self.subTest(raw=raw), self.assertRaises(ValueError):
                   read_timeout(raw)
   ```

3. Run the test module. Expect two tests and a final `OK` (Python Software Foundation, n.d.-d).

   ```powershell
   ./.venv/Scripts/python.exe -m unittest -v test_config
   ```

## Options and troubleshooting

| Option | When to use it |
| --- | --- |
| `python -m venv .venv` | Bootstrap a regular environment with pip if your Python distribution provides it. |
| `python -m venv --without-pip .venv` | Use a standard-library-only project, or provision dependencies separately. |
| `python -m unittest discover -s tests -v` | Discover tests in a project's `tests` directory with verbose reporting. |
| `python -m json.tool config.json` | Check JSON syntax and format it for inspection. Use application tests for field rules. |

If a module cannot be imported, first confirm the interpreter path and current directory. In team projects, recreate the environment from the project's documented dependency inputs instead of committing or copying `.venv`. A virtual environment isolates package selection and still runs with your operating system permissions (Python Software Foundation, n.d.-d, n.d.-e).

## Version history and security bulletins

The downloads page lists feature and maintenance releases. The 3.14 series began in October 2025 and 3.15 began in October 2026. Check the current maintenance status before you choose a series. A patch release can contain fixes for the interpreter, standard library, or libraries bundled with a particular installer (Python Software Foundation, n.d.-a, 2026).

| Bulletin | Impact and action |
| --- | --- |
| [CVE-2026-19672](https://www.python.org/downloads/release/python-3148/) | A `tarfile` extraction filter bypass could create directories outside the target. The CPython 3.14 upstream fix shipped in 3.14.8. Check your series and distribution, then update to a currently supported build that includes the fix. |

Follow the [Python security announcements](https://mail.python.org/archives/list/security-announce@python.org/) and the [Python Security page](https://www.python.org/dev/security/) for disclosure instructions. Track third-party packages and container images separately from the interpreter (Python Software Foundation, n.d.-c).

## Support and APA references

Use the [Python Help forum](https://discuss.python.org/c/help/7) for usage questions and the [CPython issue tracker](https://github.com/python/cpython/issues) for reproducible interpreter defects. Include an exact version, executable path, and minimal example when reporting a problem.

Python Software Foundation. (n.d.-a). *Download Python*. Retrieved November 28, 2026, from https://www.python.org/downloads/

Python Software Foundation. (n.d.-b). *History and license*. https://docs.python.org/3/license.html

Python Software Foundation. (n.d.-c). *Python security*. https://www.python.org/dev/security/

Python Software Foundation. (n.d.-d). *unittest — Unit testing framework*. https://docs.python.org/3/library/unittest.html

Python Software Foundation. (n.d.-e). *venv — Creation of virtual environments*. https://docs.python.org/3/library/venv.html

Python Software Foundation. (2026, September 30). *Python 3.14.8* [Release notes]. https://www.python.org/downloads/release/python-3148/

[Tools catalog](README.md) · [AI system infrastructure](../infrastructure/ai-systems.md)
