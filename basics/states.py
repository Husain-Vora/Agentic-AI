import os

# 1. typed DICT

from typing import TypedDict

class StateT(TypedDict):
    topic: str
    summary: str
    score: int


# 2. pydantic approach

from pydantic import BaseModel, field_validator

class State(BaseModel):
    topic: str
    score: int
    summary: str = ""

    @field_validator("score")
    @classmethod
    def score_positive(cls, v: int) -> int:
        if v < 0:
            raise ValueError("Score cannot be negative")
        return v


# 3. python dataclasses

from dataclasses import dataclass, field

@dataclass
class StateD:
    topic: str = ""
    summary: str = ""
    messages: list = field(default_factory=list)


# 4. with langgraph

from langgraph.graph import MessagesState

class StateL(MessagesState):
    # messages field is already included with add_messages reducer
    # just add your extra fields

    user_name: str
    language: str
