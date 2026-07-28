from __future__ import annotations

import os
from pathlib import Path

from pydantic import BaseModel, Field


class AppConfig(BaseModel):
    ollama_url: str = "http://127.0.0.1:11434"
    ollama_model: str = "qwen3.6:27b"
    ollama_timeout: float = Field(default=300.0, gt=0)
    output_dir: Path = Path("outputs")

    @classmethod
    def from_env(cls) -> "AppConfig":
        return cls(
            ollama_url=os.getenv("NEO_CORE_OLLAMA_URL", cls.model_fields["ollama_url"].default),
            ollama_model=os.getenv("NEO_CORE_OLLAMA_MODEL", cls.model_fields["ollama_model"].default),
            ollama_timeout=float(
                os.getenv("NEO_CORE_OLLAMA_TIMEOUT", cls.model_fields["ollama_timeout"].default)
            ),
            output_dir=Path(
                os.getenv("NEO_CORE_OUTPUT_DIR", str(cls.model_fields["output_dir"].default))
            ),
        )
