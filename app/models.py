# keep small Pydantic models if you need to expand
from pydantic import BaseModel
class JobRequest(BaseModel):
    type: str
    data: dict
