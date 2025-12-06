from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    preferences = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    root_path = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class AgentSessions(Base):
    __tablename__ = 'agent_sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    model_config = Column(String, primary_key=False )
    start_time = Column(DateTime, primary_key=False )
    end_time = Column(DateTime, primary_key=False )


class AgentInteractions(Base):
    __tablename__ = 'agent_interactions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    session_id = Column(Integer, primary_key=False )
    type = Column(String, primary_key=False )
    content = Column(String, primary_key=False )
    is_file_change = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class FileChangeProposals(Base):
    __tablename__ = 'file_change_proposals'
    id = Column(Integer, primary_key=True, autoincrement=True )
    interaction_id = Column(Integer, primary_key=False )
    file_path = Column(String, primary_key=False )
    original_content = Column(String, primary_key=False )
    proposed_content = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    applied_at = Column(DateTime, primary_key=False )


