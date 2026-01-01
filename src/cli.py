"""Command-line interface for Project Velvet."""

import click
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from src.features.advisor.engine import AdvisorEngine
from src.features.persona.tone_manager import ToneManager
from src.common.constants import TONE_STYLIST

console = Console()


@click.command()
@click.option(
    '--query', '-q',
    type=str,
    help='Fashion question or outfit description to critique'
)
@click.option(
    '--tone', '-t',
    type=int,
    default=TONE_STYLIST,
    help='Tone level: 1=Intern, 2=Stylist, 3=Editor (default: 2)'
)
@click.option(
    '--interactive', '-i',
    is_flag=True,
    help='Start interactive mode'
)
def main(query, tone, interactive):
    """Project Velvet: The Anna Wintour Simulator
    
    A RAG-powered fashion advisor with personality.
    """
    # Display welcome
    console.print(Panel.fit(
        "[bold magenta]Project Velvet[/bold magenta]\n"
        "[dim]The Anna Wintour Simulator[/dim]",
        border_style="magenta"
    ))
    
    # Initialize engine
    console.print("\n[yellow]Initializing fashion advisor...[/yellow]")
    engine = AdvisorEngine()
    
    # Show tone info
    tone_name = ToneManager.get_tone_name(tone)
    console.print(f"[cyan]Current Tone:[/cyan] {tone_name}\n")
    
    if interactive:
        run_interactive(engine, tone)
    elif query:
        run_single_query(engine, query, tone)
    else:
        console.print("[red]Error:[/red] Please provide --query or use --interactive mode")
        console.print("\nExamples:")
        console.print("  python src/cli.py --query \"Can I wear brown shoes with a navy suit?\"")
        console.print("  python src/cli.py --interactive --tone 3")


def run_single_query(engine: AdvisorEngine, query: str, tone: int):
    """Run a single query and display result.
    
    Args:
        engine: Advisor engine instance
        query: User query
        tone: Tone level
    """
    console.print(f"[bold]Query:[/bold] {query}\n")
    
    with console.status("[yellow]Consulting the archives...[/yellow]"):
        response = engine.get_advice(query, tone_level=tone)
    
    # Display response
    console.print("\n" + "="*60)
    console.print(Markdown(response))
    console.print("="*60 + "\n")


def run_interactive(engine: AdvisorEngine, initial_tone: int):
    """Run interactive mode.
    
    Args:
        engine: Advisor engine instance
        initial_tone: Starting tone level
    """
    tone = initial_tone
    
    console.print("[green]Interactive mode started.[/green]")
    console.print("[dim]Type 'quit' to exit, 'tone <1-3>' to change personality[/dim]\n")
    
    while True:
        try:
            # Get user input
            user_input = console.input("[bold cyan]You:[/bold cyan] ")
            
            if not user_input.strip():
                continue
            
            # Check for commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                console.print("[yellow]Goodbye![/yellow]")
                break
            
            if user_input.lower().startswith('tone '):
                try:
                    new_tone = int(user_input.split()[1])
                    tone = ToneManager.validate_tone(new_tone)
                    tone_name = ToneManager.get_tone_name(tone)
                    console.print(f"[green]Tone changed to: {tone_name}[/green]\n")
                except (ValueError, IndexError):
                    console.print("[red]Invalid tone. Use: tone <1-3>[/red]\n")
                    console.print(ToneManager.describe_tones() + "\n")
                continue
            
            if user_input.lower() == 'help':
                console.print("\n[bold]Commands:[/bold]")
                console.print("  tone <1-3>  - Change personality tone")
                console.print("  quit        - Exit interactive mode")
                console.print("  help        - Show this help\n")
                console.print(ToneManager.describe_tones() + "\n")
                continue
            
            # Process query
            with console.status("[yellow]Consulting the archives...[/yellow]"):
                response = engine.get_advice(user_input, tone_level=tone)
            
            console.print("\n[bold magenta]Advisor:[/bold magenta]")
            console.print(Markdown(response))
            console.print("")
            
        except KeyboardInterrupt:
            console.print("\n[yellow]Goodbye![/yellow]")
            break
        except Exception as e:
            console.print(f"\n[red]Error:[/red] {str(e)}\n")


if __name__ == '__main__':
    main()
