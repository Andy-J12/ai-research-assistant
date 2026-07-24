from typing import TypedDict, Annotated
import operator

class ResearchState(TypedDict):
    """
    Shared state that travels between all agents in the graph.
    Each node can read and update these fields.
    """
    user_question: str 
    search_results: Annotated[list, operator.add]
    search_try: int
    analysis: str
    sufficient_information: bool
    subjects_missing: list[str]
    summary_information: str