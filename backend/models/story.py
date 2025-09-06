from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from db.database import Base


class Story(Base):
    __tablename__ = "stories"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    session_id = Column(String, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # One-to-many relationship: a Story has many StoryNodes
    nodes = relationship("StoryNode", back_populates="story")

    # Potential future fields:
    # content = Column(String)
    # updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    # is_published = Column(Boolean, default=False)
    # author_id = Column(Integer, ForeignKey("users.id"))
    # metadata = Column(JSON, nullable=True)
    # author = relationship("User", back_populates="stories")
    # choices = relationship("Choice", back_populates="story", cascade="all, delete-orphan")


class StoryNode(Base):
    __tablename__ = "story_nodes"

    id = Column(Integer, primary_key=True, index=True)
    story_id = Column(Integer, ForeignKey("stories.id"), index=True)
    content = Column(String)
    is_root = Column(Boolean, default=False)
    is_ending = Column(Boolean, default=False)
    is_winning_ending = Column(Boolean, default=False)
    options = Column(JSON, default=list)

    # Many-to-one relationship: each StoryNode belongs to one Story
    story = relationship("Story", back_populates="nodes")
