from pydantic import BaseModel, Field


class AnalysisOutput(BaseModel):
    analysis: str = Field(
        description="Synthesis and comparison of the information found, directly answering the user's question"
    )
    sufficient_information: bool = Field(
        description="True if the information is sufficient to fully answer the user's question, False if something important is missing"
    )
    subjects_missing: list[str] = Field(
        default_factory=list,
        description="List of specific topics that still need to be researched. Empty if sufficient_information is True"
    )