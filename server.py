
from fastmcp import FastMCP
from typing import Literal, List

from parser import load_from_file, Workflow

# Load the DDD schema from the export file
print("Loading workflow data...")
domain_model: Workflow = load_from_file('export.json')
print("Workflow data loaded successfully.")

mcp = FastMCP(
    name="DDD Concepts MCP Server",
    instructions="A server that provides tools for an LLM to explore a Domain-Driven Design schema.",
)

@mcp.tool
def list_concepts(concept_type: Literal['event', 'command', 'aggregate', 'read_model']) -> List[str]:
    """Lists all available concepts of a given type."""
    names = set()
    if concept_type == 'event':
        for event in domain_model.eventsJson:
            names.add(event.description)
    else:
        title_map = {
            'command': 'Command',
            'aggregate': 'Aggregate',
            'read_model': 'Read Model'
        }
        target_title = title_map.get(concept_type)
        if target_title:
            for event in domain_model.eventsJson:
                for req in event.requirementsJson:
                    if req.cardType and req.cardType.get('title') == target_title:
                        names.add(req.description)

    return sorted(list(names))

@mcp.tool
def get_context_for_command(command_name: str) -> dict:
    """Gets the full context for a given command."""
    context = {}
    for event in domain_model.eventsJson:
        for req in event.requirementsJson:
            if req.cardType.get('title') == 'Command' and req.description == command_name:
                context['command'] = req
                context['triggering_event'] = event
                # Find related aggregate and read models in the same event
                for other_req in event.requirementsJson:
                    if other_req.cardType.get('title') == 'Aggregate':
                        context['handling_aggregate'] = other_req
                    elif other_req.cardType.get('title') == 'Read Model':
                        if 'affected_read_models' not in context:
                            context['affected_read_models'] = []
                        context['affected_read_models'].append(other_req)
                # Find Gherkin tests
                for other_req in event.requirementsJson:
                    if other_req.cardType.get('title') == 'Gherkin':
                        if 'gherkin_scenarios' not in context:
                            context['gherkin_scenarios'] = []
                        context['gherkin_scenarios'].append(other_req)
                return context
    return {}

@mcp.tool
def get_context_for_event(event_name: str) -> dict:
    """Gets the full context for a given event."""
    context = {}
    for event in domain_model.eventsJson:
        if event.description == event_name:
            context['event'] = event
            # Find related command, aggregate and read models in the same event
            for req in event.requirementsJson:
                if req.cardType.get('title') == 'Command':
                    context['triggering_command'] = req
                elif req.cardType.get('title') == 'Aggregate':
                    context['producing_aggregate'] = req
                elif req.cardType.get('title') == 'Read Model':
                    if 'updated_read_models' not in context:
                        context['updated_read_models'] = []
                    context['updated_read_models'].append(req)
            return context
    return {}

@mcp.tool
def get_schema_details(concept_name: str, concept_type: Literal['event', 'command', 'aggregate', 'read_model']) -> dict:
    """Gets the raw details for any concept in the schema."""
    if concept_type == 'event':
        for event in domain_model.eventsJson:
            if event.description == concept_name:
                return event.__dict__
    else:
        title_map = {
            'command': 'Command',
            'aggregate': 'Aggregate',
            'read_model': 'Read Model'
        }
        target_title = title_map.get(concept_type)
        if target_title:
            for event in domain_model.eventsJson:
                for req in event.requirementsJson:
                    if req.cardType.get('title') == target_title and req.description == concept_name:
                        return req.__dict__
    return {}


if __name__ == "__main__":
    mcp.run()
