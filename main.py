#!/usr/bin/env python3
"""Interactive terminal UI for the password generator."""

from rich.console import Console
from rich.panel import Panel
from rich.prompt import IntPrompt, Confirm
from rich.table import Table
from rich.text import Text

from generator import generate_password, rate_strength

console = Console()


def show_banner():
    console.print(Panel.fit(
        "[bold cyan]🔐 Password Generator[/bold cyan]\n"
        "[dim]Cryptographically secure passwords via Python's secrets module[/dim]",
        border_style="cyan",
    ))


def ask_settings():
    """Ask the user for the generation settings."""
    console.print("\n[bold]Configuration[/bold]")

    length = IntPrompt.ask(
        "  Password [cyan]length[/cyan]",
        default=16,
    )
    count = IntPrompt.ask(
        "  [cyan]How many[/cyan] passwords to generate",
        default=5,
    )
    use_digits = Confirm.ask("  Include [cyan]digits[/cyan]?", default=True)
    use_symbols = Confirm.ask("  Include [cyan]symbols[/cyan]?", default=True)
    use_uppercase = Confirm.ask("  Include [cyan]uppercase[/cyan]?", default=True)

    return length, count, use_digits, use_symbols, use_uppercase


def display_passwords(passwords):
    """Display the generated passwords in a nice table."""
    table = Table(
        title=f"\n🔑 {len(passwords)} generated password(s)",
        show_lines=False,
        header_style="bold magenta",
    )
    table.add_column("#", style="dim", justify="right", width=4)
    table.add_column("Password", style="bold white", overflow="fold")
    table.add_column("Strength", justify="center")

    for i, pwd in enumerate(passwords, 1):
        label, color = rate_strength(pwd)
        table.add_row(str(i), pwd, f"[{color}]{label}[/{color}]")

    console.print(table)


def main():
    show_banner()

    while True:
        length, count, use_digits, use_symbols, use_uppercase = ask_settings()

        try:
            passwords = [
                generate_password(
                    length=length,
                    use_digits=use_digits,
                    use_symbols=use_symbols,
                    use_uppercase=use_uppercase,
                )
                for _ in range(count)
            ]
        except ValueError as e:
            console.print(f"[red]Error:[/red] {e}")
            continue

        display_passwords(passwords)

        console.print()
        again = Confirm.ask("[cyan]Generate more[/cyan]?", default=True)
        if not again:
            console.print(
                Text("\n👋 Goodbye! Stay secure.", style="bold cyan")
            )
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[dim]Interrupted. Bye![/dim]")