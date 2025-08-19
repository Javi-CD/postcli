import json

import httpx
import typer
from rich.console import Console
from rich.json import JSON

app = typer.Typer()
console = Console()


@app.command()
def get(url: str) -> None:
    """Make a GET request to a URL

    Args:
        url (str): The URL to send the request to
    """
    try:
        response = httpx.get(url)
        console.print(f"[bold green]Status:[/bold green] {response.status_code}")
        console.print(JSON(response.text))
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")


@app.command()
def post(url: str, data: str) -> None:
    """
    Make a POST request to a URL with JSON data

    Args:
        url (str): The URL to send the request to
        data (str): The JSON data to include in the request
    """
    try:
        response = httpx.post(url, json=json.loads(data))
        console.print(f"[bold green]Status:[/bold green] {response.status_code}")
        console.print(JSON(response.text))
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")


if __name__ == "__main__":
    app()
