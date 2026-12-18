from pydantic import BaseModel

class TaskSchema(BaseModel):
    title: str
    description: str
    is_completed: bool = False

  
class TaskResponseSchema(BaseModel):
    id:int
    title: str
    description: str
    model_config = {"from_attributes": True}
    # is_completed: bool = False


class TaskMessageResponseSchema(BaseModel):
    status: str
    data: TaskResponseSchema


class TaskListResponseSchema(BaseModel):
    status: str
    data: list[TaskResponseSchema]