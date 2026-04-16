from pydantic import BaseModel, Field

class GraphResponseModel(BaseModel):
    
    """Format of how the LLM should output the response"""
    
    summary: str = Field(description="User friendly description of the user input")