import sys
from importlib.metadata import version


def show_banner(mode: str, target: str) -> None:
    """Present the startup information resolved by the native runner."""
    stream = sys.stderr
    if not stream.isatty():
        return

    release = version("papilio-faststream")
    display_target = ascii(target)[1:-1]
    try:
        from papilio_cli import show_banner as render_banner
    except ModuleNotFoundError as error:
        if error.name != "papilio_cli":
            raise
        print(
            f"papilio-faststream {release} | Starting {mode} | {display_target}",
            file=stream,
            flush=True,
        )
        return

    render_banner(
        "papilio-faststream",
        subtitle=f"Starting {mode}",
        details={"Version": release, "Target": display_target},
    )
