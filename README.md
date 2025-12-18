# LangGraph Invoice Processing Agent (HITL)

## Overview

This project implements an end-to-end invoice processing workflow using **LangGraph**, demonstrating:

- Deterministic and non-deterministic agent execution  
- Persistent workflow state across stages  
- Human-in-the-Loop (HITL) pause and resume  
- Dynamic tool selection via **Bigtool**  
- External system abstraction using **MCP (COMMON / ATLAS)**  

The workflow pauses for human review when automated matching fails and resumes execution based on the human decision.

---

## Architecture 

INTAKE → UNDERSTAND → PREPARE → RETRIEVE → MATCH_TWO_WAY
↓ (FAILED)
CHECKPOINT_HITL
↓
HITL_DECISION
↓
RECONCILE → APPROVE → POSTING → NOTIFY → COMPLETE

