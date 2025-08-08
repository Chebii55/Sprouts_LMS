from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base

class Lesson(Base):
    __tablename__ = "lessons"
    
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    
    # Lesson content
    content = Column(Text, nullable=True)  # Text content/notes
    video_url = Column(String(500), nullable=True)  # YouTube, Vimeo, etc.
    video_duration = Column(Float, nullable=True)  # Duration in minutes
    
    # Lesson order and structure
    order_index = Column(Integer, nullable=False, default=0)
    module_name = Column(String(100), nullable=True)  # Group lessons into modules
    
    # Lesson settings
    is_published = Column(Boolean, default=False)
    is_free_preview = Column(Boolean, default=False)
    estimated_duration = Column(Float, nullable=True)  # Estimated time to complete in minutes
    
    # Resources
    downloadable_resources = Column(Text, nullable=True)  # JSON array of file URLs
    external_links = Column(Text, nullable=True)  # JSON array of external links
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    course = relationship("Course", back_populates="lessons")
    progress_records = relationship("Progress", back_populates="lesson")
    
    def __repr__(self):
        return f"<Lesson(id={self.id}, title='{self.title}', course_id={self.course_id})>"
    
    @property
    def completion_rate(self):
        """Calculate completion rate for this lesson"""
        if not self.progress_records:
            return 0.0
        completed = len([p for p in self.progress_records if p.is_completed])
        return (completed / len(self.progress_records)) * 100

