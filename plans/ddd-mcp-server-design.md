# Feature Implementation Plan: DDD MCP Server

## 📋 Todo Checklist
- [x] ~~Parse the `export.json` file to extract DDD concepts.~~ ✅ Implemented
- [x] ~~Implement the `list_concepts` tool.~~ ✅ Implemented
- [x] ~~Implement the `get_context_for_command` tool.~~ ✅ Implemented
- [x] ~~Implement the `get_context_for_event` tool.~~ ✅ Implemented
- [x] ~~Implement the `get_schema_details` tool.~~ ✅ Implemented
- [x] ~~Set up a FastMCP server to expose the tools.~~ ✅ Implemented
- [x] ~~Final Review and Testing~~ ✅ Done

## 🔍 Analysis & Investigation

### Codebase Structure
The provided files are:
- `export-schema.json`: The JSON schema for the export file.
- `SCHEMA.md`: A markdown description of the schema.
- `export.json`: A sample export file containing a workflow.

The core of the data is in `export.json`. It contains an array `eventsJson` which represents the events in the system. Each event contains a `requirementsJson` array, which holds the actual DDD concepts: Commands, Aggregates, Read Models, and Gherkin tests.

### Current Architecture
There is no existing architecture. The goal is to design and build a new MCP server from scratch. We will use FastMCP, a framework for building MCP servers. The user provided a link to the FastMCP documentation, which I have reviewed.

### Dependencies & Integration Points
- **FastMCP**: The core framework for building the MCP server. The documentation can be found at https://gofastmcp.com/llms.txt.
- **Python**: The server will be implemented in Python.
- **`export.json`**: This file will be the single source of truth for the DDD schema.

### Considerations & Challenges
- The structure of `export.json` is nested. We will need to write parsing logic to extract and correlate the different DDD concepts.
- The mapping between events, commands, aggregates, and read models is implicit in the data. We need to carefully define the relationships between them. For example, a command is a requirement of an event, and it triggers that event. An aggregate is also a requirement of an event and is responsible for handling the command and emitting the event.

## 📝 Implementation Plan

### Prerequisites
- Install Python 3.
- Install FastMCP.

### Step-by-Step Implementation
1. **Step 1**: **Build the `parser.py` for `export.json`**
   - Files to modify: `parser.py` (new file)
   - Changes needed:
     - Create a Python script named `parser.py`.
     - This script will be responsible for loading and parsing the `export.json` file. The structure of this file is defined in `export-schema.json`.
     - The parser should define Python data classes that model the concepts from the schema (e.g., `Event`, `Command`, `Aggregate`, `ReadModel`).
     - It should then parse the `eventsJson` array from the `export.json` file. For each item in the array, it should parse the nested `requirementsJson` to identify and instantiate the corresponding `Command`, `Aggregate`, and `ReadModel` objects.
     - The final output of the parser should be a structured, in-memory representation of the entire domain model, making it easy to query for concepts and their relationships.
   - **Note**: It is not necessary to read the entire `export.json` file into memory at once if it is very large. The parser can be designed to process it incrementally if needed, but for the initial implementation, a full load is acceptable.

2. **Step 2**: **Set up the FastMCP Server**
   - Files to modify: `server.py` (new file)
   - Changes needed:
     - Create a new Python script for the FastMCP server.
     - Import the necessary libraries from FastMCP.
     - Initialize the server.
     - Load the parsed DDD schema from `parser.py`.

3. **Step 3**: **Implement the `list_concepts` tool**
   - Files to modify: `server.py`
   - Changes needed:
     - Define a new tool `list_concepts` with one parameter: `concept_type: Literal['event', 'command', 'aggregate', 'read_model']`.
     - The tool should return a list of names for the requested concept type.

4. **Step 4**: **Implement the `get_context_for_command` tool**
   - Files to modify: `server.py`
   - Changes needed:
     - Define a new tool `get_context_for_command` with one parameter: `command_name: str`.
     - This tool will be the core of the server. It should find the specified command in the parsed data and then gather all related information:
       - The command's description and data fields.
       - The event that is triggered by the command.
       - The aggregate that handles the command.
       - Any read models that are affected by the event.
       - Any Gherkin scenarios (Given-When-Then) related to the command.
     - The tool should return a structured response containing all this information.

5. **Step 5**: **Implement the `get_context_for_event` tool**
   - Files to modify: `server.py`
   - Changes needed:
     - Define a new tool `get_context_for_event` with one parameter: `event_name: str`.
     - Similar to the previous tool, this one should find the event and gather its context:
       - The event's description and data fields.
       - The command that triggers the event.
       - The aggregate that produces the event.
       - Any read models that are updated by the event.
     - Return a structured response.

6. **Step 6**: **Implement the `get_schema_details` tool**
   - Files to modify: `server.py`
   - Changes needed:
     - Define a new tool `get_schema_details` with two parameters: `concept_name: str` and `concept_type: Literal['event', 'command', 'aggregate', 'read_model']`.
     - This tool will provide a way to get the raw details of any concept in the schema.
     - It should find the requested concept and return its full JSON representation from the parsed data.

### Testing Strategy
- **Unit Tests**: Write unit tests for the `parser.py` to ensure the `export.json` is parsed correctly.
- **Integration Tests**: Write integration tests for the MCP server. For each tool, create a test that calls the tool with sample inputs and verifies the output.
- **Manual Testing**: Manually interact with the MCP server using an LLM to ensure the provided context is useful and accurate for development tasks.

## 🎯 Success Criteria
- The MCP server is running and exposes the defined tools.
- The tools return accurate and relevant information from the `export.json` file.
- An LLM can use the tools to get the necessary context to implement a feature based on a command or event from the DDD schema.
