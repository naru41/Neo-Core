from __future__ import annotations

import importlib
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class ToolHealth:
    name: str
    available: bool
    detail: str


class ToolAdapter(Protocol):
    name: str

    def health(self) -> ToolHealth: ...


class ExecutableAdapter:
    def __init__(self, name: str, command: str, candidates: list[Path]):
        self.name = name
        self.command = command
        self.candidates = candidates

    def health(self) -> ToolHealth:
        path = shutil.which(self.command)
        if not path:
            path = next((str(item) for item in self.candidates if item.is_file()), None)
        return ToolHealth(self.name, bool(path), path or "not installed")


class PythonModuleAdapter:
    def __init__(self, name: str, module: str):
        self.name = name
        self.module = module

    def health(self) -> ToolHealth:
        try:
            importlib.import_module(self.module)
        except (ImportError, RuntimeError) as error:
            return ToolHealth(self.name, False, str(error))
        return ToolHealth(self.name, True, self.module)


def external_tool_health() -> list[ToolHealth]:
    blender = sorted(
        Path("C:/Program Files/Blender Foundation").glob("Blender */blender.exe"),
        reverse=True,
    )
    unity = sorted(
        Path("C:/Program Files/Unity/Hub/Editor").glob("*/Editor/Unity.exe"),
        reverse=True,
    )
    adapters: list[ToolAdapter] = [
        ExecutableAdapter("Blender", "blender", blender),
        ExecutableAdapter("Unity", "Unity", unity),
        PythonModuleAdapter("OpenSeesPy", "openseespy.opensees"),
        PythonModuleAdapter("PyChrono", "pychrono"),
    ]
    return [adapter.health() for adapter in adapters]
