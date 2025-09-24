
import json
from dataclasses import dataclass, field
from typing import List, Optional, Dict

# Based on the export-schema.json

@dataclass
class Color:
    red: int
    green: int
    blue: int
    rgb: str

@dataclass
class DataField:
    name: str
    cardinality: Optional[str] = None
    exampleData: Optional[str] = None
    relatedEntityId: Optional[str] = None
    type: Optional[str] = None
    tags: Optional[List[str]] = None
    hideInForm: Optional[bool] = None
    dataFields: Optional[List['DataField']] = None

@dataclass
class DataModel:
    name: str
    type: str
    cardId: str
    dataFields: List[DataField]

@dataclass
class Requirement:
    id: str
    description: str
    creatorId: str
    sortkey: str
    done: bool
    version: int
    creator: Dict
    attachments: List
    cardTypeId: str
    cardType: Dict
    comments: List
    reactions: List
    created: Optional[str] = None
    updated: Optional[str] = None
    releaseNo: Optional[str] = None
    assignee: Optional[Dict] = None
    boundedContext: Optional[str] = None
    entityId: Optional[str] = None
    cardinality: Optional[str] = None

@dataclass
class Event:
    id: str
    laneId: str
    description: str
    type: str
    version: int
    parents: List[str]
    offset: int
    dataModels: List[DataModel]
    requirementsJson: List[Requirement]
    groupId: Optional[str] = None
    conditionLabel: Optional[str] = None
    conditionLabels: Optional[List[str]] = None
    subprocess: Optional[str] = None
    color: Optional[Dict] = None

@dataclass
class Lane:
    id: str
    name: str

@dataclass
class Workflow:
    id: str
    projectId: str
    name: str
    accessLevel: str
    version: int
    lanesVersion: int
    status: int
    updatedAt: str
    lanes: List[Lane]
    eventDefinition: Dict
    roleDefinition: Dict
    eventsJson: List[Event]
    sameAsVersion: Optional[int] = None
    starred: Optional[bool] = None
    aiDescription: Optional[str] = None
    aiVersion: Optional[int] = None
    updateNote: Optional[Dict] = None


def load_from_file(filepath: str) -> Workflow:
    """Loads and parses the workflow from a JSON file."""
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    # A more robust implementation would use a library like marshmallow or pydantic
    # for proper validation and deserialization from the schema.
    # For this implementation, we'll do a direct-ish mapping.

    events = []
    for event_data in data.get('eventsJson', []):
        requirements = []
        for req_data in event_data.get('requirementsJson', []):
            if 'requirementId' in req_data:
                req_data['id'] = req_data.pop('requirementId')
            if 'requirementIndex' in req_data:
                del req_data['requirementIndex']
            if 'eventId' in req_data:
                del req_data['eventId']
            if 'eventIndex' in req_data:
                del req_data['eventIndex']
            requirements.append(Requirement(**req_data))
        
        data_models = []
        for dm_data in event_data.get('dataModels') or []:
            fields = []
            for field_data in dm_data.get('dataFields', []):
                # This could be recursive for nested dataFields
                fields.append(DataField(**field_data))
            dm_data['dataFields'] = fields
            data_models.append(DataModel(**dm_data))

        event_data['requirementsJson'] = requirements
        event_data['dataModels'] = data_models
        events.append(Event(**event_data))

    data['eventsJson'] = events
    
    lanes = [Lane(**lane_data) for lane_data in data.get('lanes', [])]
    data['lanes'] = lanes

    if 'dataModels' in data:
        del data['dataModels']
    if 'boundedContexts' in data:
        del data['boundedContexts']
    if 'groups' in data:
        del data['groups']
    if 'canAppliconExport' in data:
        del data['canAppliconExport']

    return Workflow(**data)

if __name__ == '__main__':
    # Example usage:
    workflow_data = load_from_file('export.json')
    print(f"Loaded workflow: {workflow_data.name}")
    print(f"Found {len(workflow_data.eventsJson)} events.")

    # You can now access the data in a structured way
    # For example, printing the description of the first requirement of the first event
    if workflow_data.eventsJson and workflow_data.eventsJson[0].requirementsJson:
        print(f"First requirement of first event: {workflow_data.eventsJson[0].requirementsJson[0].description}")

