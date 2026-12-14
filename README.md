# Google IT Automation with Python — Practice Files

Practice files for the Google IT Automation with Python Professional Certificate. This repository contains course-provided exercises and personal learning work, rather than a standalone production application.

## Contents

| Course / lab | Files | Topic |
| --- | --- | --- |
| [Course 3, Lab 4](Course3/Lab4/) | `validations.py` | Python username validation |
| [Course 4, Lab 4](Course4/Lab4/) | `employees-with-date.csv` | CSV practice data |
| [Course 5, Lab 3](Course5/Lab3/) | `hello_cloud.py`, `hello_cloud.service` | HTTP service and Linux systemd |

## Local Python exercises

Requires Python 3; no third-party packages are needed for the validation module or its tests. From the repository root:

```bash
python3 -m unittest discover -s tests -v
```

The username validator checks minimum length, permitted lowercase ASCII letters, numbers, dots and underscores, and rejects names starting with a number. The tests cover valid and invalid names, boundary lengths, trailing newlines and invalid arguments.

## Cloud lab

The course's HTTP server defaults to port 8000 and returns the hostname and an IP address. Its systemd unit is an example of a Linux service configuration. The server binds to all network interfaces; use it only in an isolated course lab, not on a public-facing host. Follow the course instructions rather than installing the example service on a production machine.

## Attribution and license

The original training materials, notices and contribution guidelines are retained. The repository includes the [Apache 2.0 license](LICENSE); see also [contribution guidelines](docs/contributing.md).
