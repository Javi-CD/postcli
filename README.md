# PostCLI

A **mini Postman in the terminal** built with **Python**, using:

- [uv](https://github.com/astral-sh/uv) as the **environment and
  dependency manager**
- [httpx](https://www.python-httpx.org/) as the HTTP client
- [rich](https://rich.readthedocs.io/en/stable/) for colored output
- [typer](https://typer.tiangolo.com/) for building the CLI

This project was created mainly to **test the `uv` package manager** and
learn how to configure, install dependencies, and create a **simple but
useful CLI**.

---

## Features

- Perform **GET and POST** requests to any API
- Display responses as **formatted JSON** in the terminal
- CLI is easy to extend (PUT, DELETE, PATCH, headers, etc.)

---

## Requirements

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) installed globally

Install `uv` (if you do not have it yet):

```bash
pip install uv
```

---

## Project Setup

Clone the repository and navigate into the folder:

```bash
git clone https://github.com/Javi-CD/postcli.git
cd postcli
```

Initialize the project (creates environment and installs dependencies
with `uv`):

```bash
uv sync
```

---

## Usage

Run directly with `uv`:

```bash
uv run postcli get https://jsonplaceholder.typicode.com/posts/1
```

Example output:

```json
    Status: 200
    {
        "userId": 1,
        "id": 1,
        "title": "sunt aut facere repellat provident occaecati",
        "body": "quia et suscipit..."
    }
```

Example POST:

```bash
uv run postcli post https://jsonplaceholder.typicode.com/posts '{"title":"foo","body":"bar","userId":1}'
```

---

## Install as a global command

If you want to use `postcli` as a system-wide tool:

```bash
uv tool install .
```

Then you can run:

```bash
postcli get https://jsonplaceholder.typicode.com/posts/1
```

from any folder.

---

## What You Learn With This Project

- How to start a project with `uv` (`uv init`)
- How to add dependencies (`uv add rich httpx typer`)
- How to define **CLI scripts** in `pyproject.toml`
- How to use `uv run` and `uv tool install`
- How to build a real CLI in Python with `typer` + `rich`

---

## Future Improvements

- Support for `PUT`, `PATCH`, `DELETE`
- Send **custom headers** (`--header "Authorization: Bearer..."`)
- Save and execute request collections
- Support for authentication (JWT, Basic Auth, etc.)
- Better error and timeout handling

---

## License

MIT License -- free to use, modify and share.
