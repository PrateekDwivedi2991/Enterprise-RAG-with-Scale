from typing import TypedDict,List,Annotated
import operator

class AgentState(TypedDict):
    """
    Represents the state of an agent in a multi-agent system.
    """
    messages:Annotated[List[str], operator.add]
    current_query:str
    documents:List[str]
    plan:List[str]
    status:str
    final_answer:str