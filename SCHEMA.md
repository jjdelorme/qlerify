# Workflow Export Schema

This document provides a high-level overview of the `Workflow Export` JSON schema. The schema defines the data structure for exporting a complete workflow, including its process flow, associated data, and business requirements.

## High-Level Description

The schema is designed around a central `Workflow` object, which acts as the main container for all other elements. The key components are:

*   **Workflow**: The root entity that holds metadata about the export, such as its name, version, and project ID. It contains all the lanes and events that constitute the process.
*   **Lanes**: These represent high-level stages or actor roles within the workflow, similar to swimlanes in a process diagram. Each event in the workflow is assigned to a specific lane.
*   **Events (`eventsJson`)**: These are the core building blocks of the process flow. Each event represents a single step, action, or decision point. Events are linked to each other through a `parents` array, forming a directed graph that defines the sequence of operations.
*   **Data Models (`dataModels`)**: Each event can have associated data models that define the structure of the data it processes. These models are composed of `dataFields`.
*   **Data Fields (`dataField`)**: These define the individual attributes of a data model. They can be nested to create complex, hierarchical data structures.
*   **Requirements (`requirementsJson`)**: These represent the specific business rules, user stories, or functional requirements associated with an event. Each requirement contains details such as its description, creator, and status.

## Entity Relationship Diagram

The following diagram illustrates the relationships between the main entities in the schema.

```mermaid
erDiagram
    WORKFLOW ||--|{ LANE : "contains"
    WORKFLOW ||--|{ EVENT : "contains"
    LANE ||--|{ EVENT : "groups"
    EVENT }o--o{ EVENT : "links to (parents)"
    EVENT ||--|{ DATAMODEL : "defines"
    DATAMODEL ||--|{ DATAFIELD : "has"
    DATAFIELD }o--o{ DATAFIELD : "nests"
    EVENT ||--|{ REQUIREMENT : "has"
    REQUIREMENT ||--|| CREATOR : "created by"
    REQUIREMENT ||--|| CARDTYPE : "has type"

    WORKFLOW {
        string id
        string name
        integer version
        string status
    }

    LANE {
        string id
        string name
    }

    EVENT {
        string id
        string description
        string type
        string laneId
    }

    DATAMODEL {
        string name
        string type
        string cardId
    }

    DATAFIELD {
        string name
        string type
    }

    REQUIREMENT {
        string id
        string description
        string creatorId
        string cardTypeId
    }

    CREATOR {
        string id
        string firstname
        string lastname
    }

    CARDTYPE {
        string id
        string title
    }
```
