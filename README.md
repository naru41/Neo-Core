# Neo-Core City Generator

Implementation of Phases 0–6 from the Master Specification. It creates
validated JSON city specifications while preserving the canon in
`Plan/Neo-Core_World_Setting_for_Codex.md`.

Codex orchestrates the pipeline. Ollama proposes JSON city concepts that
Pydantic validates before deterministic generation.
Deterministic validators remain the authority for topology, traceability, and
sector identity.

The planner parses Ring, sector, spine, torque-budget, and seed requirements.
Ollama receives solver feedback for up to three attempts; invalid output falls
back to deterministic generation and repair.
Structured planning disables extended model thinking and falls back
deterministically after the configured 240-second timeout.

## Setup

```powershell
python3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

Python 3.12 is required by the pinned OpenSeesPy 3.8.0.0 Windows runtime.
OpenSeesPy commercial redistribution may require a separate UC Berkeley
license; review its official license before distribution.

Ollama defaults to `http://127.0.0.1:11434` and `qwen3.6:27b`. Override them with:

```powershell
$env:NEO_CORE_OLLAMA_URL = "http://127.0.0.1:11434"
$env:NEO_CORE_OLLAMA_MODEL = "qwen3.6:27b"
```

## Commands

```powershell
neo-core doctor
neo-core plan --mock --seed 42
neo-core plan --prompt "Generate a Ring 4 prototype district."
neo-core validate outputs/city_spec.json
neo-core validate-identity outputs/city_spec.json
neo-core analyze-structure outputs/city_spec.json
pytest
```

`--mock` is deterministic and is the reproducible engineering baseline.
Without it, the local Ollama model proposes the JSON and the same validators
accept or reject the result.

`doctor` also reports adapter health for OpenSeesPy, Blender, Unity, and
PyChrono. OpenSeesPy powers Phase 6; the remaining tools stay deferred until
their Master phases.

## Current boundary

This phase produces validated city engineering data and OpenSeesPy structural
reports. Blender, Unity, and PyChrono remain deferred.
