from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_agent_interactions_id(db: Session, id: int):

    query = db.query(models.AgentInteractions)
    query = query.filter(and_(models.AgentInteractions.id == id))

    agent_interactions_one = query.first()

    agent_interactions_one = (
        (
            agent_interactions_one.to_dict()
            if hasattr(agent_interactions_one, "to_dict")
            else vars(agent_interactions_one)
        )
        if agent_interactions_one
        else agent_interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_interactions_one": agent_interactions_one},
    }
    return res


async def post_agent_interactions(db: Session, raw_data: schemas.PostAgentInteractions):
    session_id: int = raw_data.session_id
    type: str = raw_data.type
    content: str = raw_data.content
    is_file_change: int = raw_data.is_file_change
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "type": type,
        "content": content,
        "created_at": created_at,
        "session_id": session_id,
        "is_file_change": is_file_change,
    }
    new_agent_interactions = models.AgentInteractions(**record_to_be_added)
    db.add(new_agent_interactions)
    db.commit()
    db.refresh(new_agent_interactions)
    agent_interactions_inserted_record = new_agent_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "agent_interactions_inserted_record": agent_interactions_inserted_record
        },
    }
    return res


async def put_agent_interactions_id(
    db: Session, raw_data: schemas.PutAgentInteractionsId
):
    id: int = raw_data.id
    session_id: int = raw_data.session_id
    type: str = raw_data.type
    content: str = raw_data.content
    is_file_change: int = raw_data.is_file_change
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AgentInteractions)
    query = query.filter(and_(models.AgentInteractions.id == id))
    agent_interactions_edited_record = query.first()

    if agent_interactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "content": content,
            "created_at": created_at,
            "session_id": session_id,
            "is_file_change": is_file_change,
        }.items():
            setattr(agent_interactions_edited_record, key, value)

        db.commit()
        db.refresh(agent_interactions_edited_record)

        agent_interactions_edited_record = (
            agent_interactions_edited_record.to_dict()
            if hasattr(agent_interactions_edited_record, "to_dict")
            else vars(agent_interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_interactions_edited_record": agent_interactions_edited_record},
    }
    return res


async def delete_agent_interactions_id(db: Session, id: int):

    query = db.query(models.AgentInteractions)
    query = query.filter(and_(models.AgentInteractions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        agent_interactions_deleted = record_to_delete.to_dict()
    else:
        agent_interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_interactions_deleted": agent_interactions_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    preferences: str = raw_data.preferences
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "username": username,
        "created_at": created_at,
        "preferences": preferences,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    preferences: str = raw_data.preferences
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "created_at": created_at,
            "preferences": preferences,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_file_change_proposals(
    db: Session, raw_data: schemas.PostFileChangeProposals
):
    interaction_id: int = raw_data.interaction_id
    file_path: str = raw_data.file_path
    original_content: str = raw_data.original_content
    proposed_content: str = raw_data.proposed_content
    status: str = raw_data.status
    applied_at: str = convert_to_datetime(raw_data.applied_at)

    record_to_be_added = {
        "status": status,
        "file_path": file_path,
        "applied_at": applied_at,
        "interaction_id": interaction_id,
        "original_content": original_content,
        "proposed_content": proposed_content,
    }
    new_file_change_proposals = models.FileChangeProposals(**record_to_be_added)
    db.add(new_file_change_proposals)
    db.commit()
    db.refresh(new_file_change_proposals)
    file_change_proposals_inserted_record = new_file_change_proposals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "file_change_proposals_inserted_record": file_change_proposals_inserted_record
        },
    }
    return res


async def put_file_change_proposals_id(
    db: Session, raw_data: schemas.PutFileChangeProposalsId
):
    id: int = raw_data.id
    interaction_id: int = raw_data.interaction_id
    file_path: str = raw_data.file_path
    original_content: str = raw_data.original_content
    proposed_content: str = raw_data.proposed_content
    status: str = raw_data.status
    applied_at: str = convert_to_datetime(raw_data.applied_at)

    query = db.query(models.FileChangeProposals)
    query = query.filter(and_(models.FileChangeProposals.id == id))
    file_change_proposals_edited_record = query.first()

    if file_change_proposals_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "file_path": file_path,
            "applied_at": applied_at,
            "interaction_id": interaction_id,
            "original_content": original_content,
            "proposed_content": proposed_content,
        }.items():
            setattr(file_change_proposals_edited_record, key, value)

        db.commit()
        db.refresh(file_change_proposals_edited_record)

        file_change_proposals_edited_record = (
            file_change_proposals_edited_record.to_dict()
            if hasattr(file_change_proposals_edited_record, "to_dict")
            else vars(file_change_proposals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "file_change_proposals_edited_record": file_change_proposals_edited_record
        },
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    root_path: str = raw_data.root_path
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "user_id": user_id,
            "root_path": root_path,
            "created_at": created_at,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def get_agent_sessions_id(db: Session, id: int):

    query = db.query(models.AgentSessions)
    query = query.filter(and_(models.AgentSessions.id == id))

    agent_sessions_one = query.first()

    agent_sessions_one = (
        (
            agent_sessions_one.to_dict()
            if hasattr(agent_sessions_one, "to_dict")
            else vars(agent_sessions_one)
        )
        if agent_sessions_one
        else agent_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_sessions_one": agent_sessions_one},
    }
    return res


async def post_agent_sessions(db: Session, raw_data: schemas.PostAgentSessions):
    project_id: int = raw_data.project_id
    user_id: int = raw_data.user_id
    model_config: str = raw_data.model_config
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)

    record_to_be_added = {
        "user_id": user_id,
        "end_time": end_time,
        "project_id": project_id,
        "start_time": start_time,
        "model_config": model_config,
    }
    new_agent_sessions = models.AgentSessions(**record_to_be_added)
    db.add(new_agent_sessions)
    db.commit()
    db.refresh(new_agent_sessions)
    agent_sessions_inserted_record = new_agent_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_sessions_inserted_record": agent_sessions_inserted_record},
    }
    return res


async def put_agent_sessions_id(db: Session, raw_data: schemas.PutAgentSessionsId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    user_id: int = raw_data.user_id
    model_config: str = raw_data.model_config
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)

    query = db.query(models.AgentSessions)
    query = query.filter(and_(models.AgentSessions.id == id))
    agent_sessions_edited_record = query.first()

    if agent_sessions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "end_time": end_time,
            "project_id": project_id,
            "start_time": start_time,
            "model_config": model_config,
        }.items():
            setattr(agent_sessions_edited_record, key, value)

        db.commit()
        db.refresh(agent_sessions_edited_record)

        agent_sessions_edited_record = (
            agent_sessions_edited_record.to_dict()
            if hasattr(agent_sessions_edited_record, "to_dict")
            else vars(agent_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_sessions_edited_record": agent_sessions_edited_record},
    }
    return res


async def delete_agent_sessions_id(db: Session, id: int):

    query = db.query(models.AgentSessions)
    query = query.filter(and_(models.AgentSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        agent_sessions_deleted = record_to_delete.to_dict()
    else:
        agent_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_sessions_deleted": agent_sessions_deleted},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_agent_interactions(db: Session):

    query = db.query(models.AgentInteractions)

    agent_interactions_all = query.all()
    agent_interactions_all = (
        [new_data.to_dict() for new_data in agent_interactions_all]
        if agent_interactions_all
        else agent_interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_interactions_all": agent_interactions_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_file_change_proposals_id(db: Session, id: int):

    query = db.query(models.FileChangeProposals)
    query = query.filter(and_(models.FileChangeProposals.id == id))

    file_change_proposals_one = query.first()

    file_change_proposals_one = (
        (
            file_change_proposals_one.to_dict()
            if hasattr(file_change_proposals_one, "to_dict")
            else vars(file_change_proposals_one)
        )
        if file_change_proposals_one
        else file_change_proposals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"file_change_proposals_one": file_change_proposals_one},
    }
    return res


async def get_file_change_proposals(db: Session):

    query = db.query(models.FileChangeProposals)

    file_change_proposals_all = query.all()
    file_change_proposals_all = (
        [new_data.to_dict() for new_data in file_change_proposals_all]
        if file_change_proposals_all
        else file_change_proposals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"file_change_proposals_all": file_change_proposals_all},
    }
    return res


async def get_agent_sessions(db: Session):

    query = db.query(models.AgentSessions)

    agent_sessions_all = query.all()
    agent_sessions_all = (
        [new_data.to_dict() for new_data in agent_sessions_all]
        if agent_sessions_all
        else agent_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agent_sessions_all": agent_sessions_all},
    }
    return res


async def delete_file_change_proposals_id(db: Session, id: int):

    query = db.query(models.FileChangeProposals)
    query = query.filter(and_(models.FileChangeProposals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        file_change_proposals_deleted = record_to_delete.to_dict()
    else:
        file_change_proposals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"file_change_proposals_deleted": file_change_proposals_deleted},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    root_path: str = raw_data.root_path
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "user_id": user_id,
        "root_path": root_path,
        "created_at": created_at,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res
