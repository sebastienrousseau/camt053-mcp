# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What the manual pages say that the parsers do not know.

``scripts/gen_cli_docs.py`` puts this beside the options and commands it
reads from each program's own parser. Every example here has been run.
"""

from __future__ import annotations

from dataclasses import dataclass

Terms = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Page:
    """The hand-written part of one program's manual page."""

    program: str
    summary: str
    parser: str
    description: tuple[str, ...]
    exit_status: Terms
    examples: Terms
    see_also: tuple[str, ...]
    environment: Terms = ()
    files: Terms = ()


REPOSITORY = "https://github.com/sebastienrousseau/camt053-mcp"

PAGES = (
    Page(
        program="camt053-mcp",
        summary="MCP server for ISO 20022 bank statements and reversals",
        parser="camt053_mcp._args:build_parser",
        description=(
            "camt053-mcp is a Model Context Protocol (MCP) server. It gives "
            "the tools of the camt053 library to an AI assistant: read bank "
            "statements, check records and account numbers, and write "
            "reversing entries.",
            "An MCP client starts it and speaks to it on the standard input "
            "and output. With --transport it listens for HTTP instead. Only "
            "--transport=http asks its callers for a token; the others that "
            "listen have no sign-in, so keep them on this computer.",
        ),
        exit_status=(
            ("0", "The server ended, or printed its help or version."),
            (
                "1",
                "The server could not start: a port or address is wrong, or "
                "--transport=http has no token or OAuth settings.",
            ),
            ("2", "The options are wrong."),
        ),
        environment=(
            (
                "CAMT053_MCP_TOKEN",
                "The shared token that --transport=http asks for. For "
                "development; it is ignored when OAuth is set.",
            ),
            (
                "CAMT053_MCP_OAUTH_ISSUER",
                "The OAuth 2.1 server that issues the tokens. Needs "
                "CAMT053_MCP_OAUTH_AUDIENCE as well.",
            ),
            (
                "CAMT053_MCP_OAUTH_AUDIENCE",
                "The address of this server, which each token must name.",
            ),
            (
                "CAMT053_MCP_OAUTH_JWKS_URL",
                "Where the keys of the issuer are. Default: "
                "/.well-known/jwks.json at the issuer.",
            ),
            (
                "CAMT053_MCP_OAUTH_SCOPES",
                "The scopes each token must have, with spaces between them. "
                "Default: none.",
            ),
            (
                "CAMT053_AUDIT_HMAC_KEY",
                "The secret that chains the audit records, so that a change "
                "in them shows. Default: no chain.",
            ),
            (
                "OTEL_EXPORTER_OTLP_ENDPOINT",
                "Where traces go when --otel-endpoint is empty.",
            ),
        ),
        examples=(
            (
                "Add the server to an MCP client, in the client's "
                "configuration:",
                '{ "mcpServers": { "camt053": { "command": "camt053-mcp" } } }',
            ),
            (
                "Listen on this computer at http://127.0.0.1:8000/mcp:",
                "camt053-mcp --transport streamable-http",
            ),
            (
                "Listen with a token, for development:",
                "CAMT053_MCP_TOKEN=secret camt053-mcp --transport http "
                "--bind 127.0.0.1:8053",
            ),
            ("Check which version is installed:", "camt053-mcp --version"),
        ),
        see_also=(
            "The core library and its command: camt053(1)",
            "https://github.com/sebastienrousseau/camt053-mcp",
        ),
    ),
)
