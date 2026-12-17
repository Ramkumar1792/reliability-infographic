# Fault Tree Analysis (FTA)

FTA is a top-down deductive method that starts with a defined top event and decomposes contributing events using logical gates.

## Core steps
1. Define the top event and operating conditions.
2. Establish the system boundary and resolution level.
3. Decompose causes using AND/OR logic.
4. Identify basic events and unavailable/undeveloped events.
5. Check completeness, dependencies and common-cause assumptions.
6. Quantify only when credible event data and gate assumptions are available.

An OR gate occurs when any input event can produce the output event. An AND gate requires all input events. Real systems may include dependencies that simple independent-event calculations do not capture.

## Generic logic illustration

The diagram is deliberately abstract and does not represent an aircraft engine or a real hazard assessment.

```mermaid
flowchart TD
    T[Top event: system function unavailable]
    O{OR gate}
    A[Path A unavailable]
    B[Path B unavailable]
    G1{AND gate}
    A1[Condition A1]
    A2[Condition A2]
    T --> O
    O --> A
    O --> B
    A --> G1
    G1 --> A1
    G1 --> A2
```

## Quantification cautions

For an OR gate, the simple independent-event approximation is not valid when inputs are dependent or share common causes. For an AND gate, multiplying input probabilities assumes independence. Document dependencies, common-cause events, mission time, component states and data sources before quantifying.
