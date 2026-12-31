# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The command line of ``camt053-mcp``.

``server.main`` parses with ``build_parser``, and ``make man`` generates
the manual page from it, so the page cannot differ from the program.
"""

from __future__ import annotations

import argparse

from . import __version__, _cli, _transports
from . import transport as _transport


def build_parser() -> argparse.ArgumentParser:
    """Build the parser of ``camt053-mcp``."""
    parser = argparse.ArgumentParser(
        prog="camt053-mcp",
        description=(
            f"camt053-mcp {__version__}: an MCP server. Speaks stdio by "
            "default; --transport=http serves authenticated streamable "
            "HTTP for shared multi-tenant deployments (OAuth 2.1 via the "
            "CAMT053_MCP_OAUTH_* environment variables, or the "
            f"static dev-mode {_transport.TOKEN_ENV} token); "
            "--transport=streamable-http and --transport=sse serve the "
            "suite's unauthenticated HTTP transports on --host/--port."
        ),
        # ``_cli.add_arguments`` defines ``--transport`` with the
        # suite's three choices; the definition below replaces it with
        # the four this server speaks while keeping ``--host``/``--port``.
        conflict_handler="resolve",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"camt053-mcp {__version__}",
    )
    _cli.add_arguments(parser)
    _add_own_arguments(parser)
    return parser


def _add_own_arguments(parser: argparse.ArgumentParser) -> None:
    """Add the options that only this server of the suite has."""
    parser.add_argument(
        "--transport",
        choices=("stdio", "http", *_transports.TRANSPORTS[1:]),
        default="stdio",
        help=(
            "MCP transport to serve: 'stdio' (default; launched by a "
            "local MCP client), 'http' (authenticated streamable HTTP, "
            "see transport.py: mandatory bearer-token auth on --bind), "
            "'streamable-http' (HTTP at --host:--port/mcp, protocol "
            "2026-07-28 and 2025-11-25, no auth) or 'sse' (the older "
            "HTTP+SSE transport at /sse and /messages/, no auth)."
        ),
    )
    parser.add_argument(
        "--bind",
        default=_transport.DEFAULT_BIND,
        metavar="HOST:PORT",
        help=(
            "HOST:PORT to listen on with --transport=http "
            f"(default: {_transport.DEFAULT_BIND}). Ignored for stdio."
        ),
    )
    parser.add_argument(
        "--otel-endpoint",
        default=None,
        metavar="URL",
        help=(
            "Enable OpenTelemetry tracing and export spans to this "
            "OTLP/HTTP endpoint (e.g. http://collector:4318/v1/traces). "
            "Requires the optional '[otel]' extra; without it tracing is "
            "silently skipped. When the flag is given without a URL "
            "(empty), the standard OTEL_EXPORTER_OTLP_ENDPOINT environment "
            "variable is used. Applies to every transport."
        ),
    )
