from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException, status


def create_task(body: TaskSchema, db: Session):
    data = body.model_dump()
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"],
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"status": "Task created successfully...", "data": new_task}


def get_tasks(db: Session):
    tasks = db.query(TaskModel).all()
    return {
        "status": "All Tasks retrieved successfully...",
        "data": tasks,
    }


def get_one_task(task_id: int, db: Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return {"status": "Task retrieved successfully...", "data": task}


def update_task(task_id: int, body: TaskSchema, db: Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    data = body.model_dump()

    for field, value in data.items():
        setattr(one_task, field, value)
    
    # one_task.title = data["title"]
    # one_task.description = data["description"]
    # one_task.is_completed = data["is_completed"]
    
    db.add(one_task)
    db.commit()
    db.refresh(one_task)
    return {"status": "Task updated successfully...", "data": one_task}


def delete_task(task_id: int, db: Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )

    db.delete(one_task)
    db.commit()
    return {"status": "Task deleted successfully...", "data": one_task}