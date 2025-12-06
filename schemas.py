from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    root_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    root_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AgentSessions(BaseModel):
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    model_config: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None


class ReadAgentSessions(BaseModel):
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    model_config: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    class Config:
        from_attributes = True


class AgentInteractions(BaseModel):
    session_id: Optional[int]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_file_change: Optional[int]=None
    created_at: Optional[Any]=None


class ReadAgentInteractions(BaseModel):
    session_id: Optional[int]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_file_change: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FileChangeProposals(BaseModel):
    interaction_id: Optional[int]=None
    file_path: Optional[str]=None
    original_content: Optional[str]=None
    proposed_content: Optional[str]=None
    status: Optional[str]=None
    applied_at: Optional[Any]=None


class ReadFileChangeProposals(BaseModel):
    interaction_id: Optional[int]=None
    file_path: Optional[str]=None
    original_content: Optional[str]=None
    proposed_content: Optional[str]=None
    status: Optional[str]=None
    applied_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAgentInteractions(BaseModel):
    session_id: Optional[int]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_file_change: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAgentInteractionsId(BaseModel):
    id: int = Field(...)
    session_id: Optional[int]=None
    type: Optional[str]=None
    content: Optional[str]=None
    is_file_change: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    preferences: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFileChangeProposals(BaseModel):
    interaction_id: Optional[int]=None
    file_path: Optional[str]=None
    original_content: Optional[str]=None
    proposed_content: Optional[str]=None
    status: Optional[str]=None
    applied_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFileChangeProposalsId(BaseModel):
    id: int = Field(...)
    interaction_id: Optional[int]=None
    file_path: Optional[str]=None
    original_content: Optional[str]=None
    proposed_content: Optional[str]=None
    status: Optional[str]=None
    applied_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    root_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAgentSessions(BaseModel):
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    model_config: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutAgentSessionsId(BaseModel):
    id: int = Field(...)
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    model_config: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    root_path: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAgentInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for get_agent_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAgentInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_agent_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAgentSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_agent_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAgentSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_agent_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFileChangeProposalsIdQueryParams(BaseModel):
    """Query parameter validation for get_file_change_proposals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFileChangeProposalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_file_change_proposals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
