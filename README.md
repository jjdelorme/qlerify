# DDD Concepts MCP Server

This project implements a Model Context Protocol (MCP) server that exposes a Domain-Driven Design (DDD) schema to a Large Language Model (LLM) like Gemini. The server provides tools for the LLM to explore and understand the DDD concepts, enabling it to assist with development tasks.

## Features

The MCP server exposes the following tools:

*   `list_concepts(concept_type: Literal['event', 'command', 'aggregate', 'read_model'])`: Lists all available concepts of a given type.
*   `get_context_for_command(command_name: str)`: Gets the full context for a given command, including the triggering event, handling aggregate, affected read models, and Gherkin scenarios.
*   `get_context_for_event(event_name: str)`: Gets the full context for a given event, including the triggering command, producing aggregate, and updated read models.
*   `get_schema_details(concept_name: str, concept_type: Literal['event', 'command', 'aggregate', 'read_model'])`: Gets the raw details for any concept in the schema.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```
2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```
3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run the server:**
    ```bash
    python server.py
    ```

## Gemini CLI Integration

This MCP server can be integrated with the Gemini CLI to extend its capabilities.

### Prerequisites

*   **Install Gemini CLI:**
    ```bash
    npm install -g @google/gemini-cli@latest
    ```
*   **Install FastMCP:**
    ```bash
    pip install fastmcp>=2.12.3
    ```

### Installation

1.  **Run the installation command:**
    From within the project directory, run the following command to install the MCP server in Gemini CLI:
    ```bash
    fastmcp install gemini-cli server.py
    ```
2.  **Verify the installation:**
    Launch Gemini CLI and run the `/mcp` command to verify that the server and its tools are available.
