from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from database import Base

class AssignmentType(enum.Enum):
    ESSAY = "essay"
    PROJECT = "project"
    CODING = "coding"
    PRESENTATION = "presentation"
    OTHER = "other"

class Assignment(Base):
    __tablename__ = "assignments"
    
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    instructions = Column(Text, nullable=True)
    
    # Assignment details
    assignment_type = Column(String(50), default=AssignmentType.ESSAY.value)
    max_points = Column(Float, default=100.0)
    passing_score = Column(Float, default=70.0)
    
    # Timing
    due_date = Column(DateTime(timezone=True), nullable=True)
    available_from = Column(DateTime(timezone=True), nullable=True)
    available_until = Column(DateTime(timezone=True), nullable=True)
    
    # Settings
    is_published = Column(Boolean, default=False)
    allow_late_submission = Column(Boolean, default=True)
    max_attempts = Column(Integer, default=1)
    
    # Resources
    attachment_urls = Column(Text, nullable=True)  # JSON array of file URLs
    rubric = Column(Text, nullable=True)  # Grading rubric
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    course = relationship("Course", back_populates="assignments")
    submissions = relationship("AssignmentSubmission", back_populates="assignment")
    
    def __repr__(self):
        return f"<Assignment(id={self.id}, title='{self.title}', course_id={self.course_id})>"

class AssignmentSubmission(Base):
    __tablename__ = "assignment_submissions"
    
    id = Column(Integer, primary_key=True, index=True)
    assignment_id = Column(Integer, ForeignKey("assignments.id"), nullable=False)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Submission content
    content = Column(Text, nullable=True)  # Text submission
    file_urls = Column(Text, nullable=True)  # JSON array of submitted files
    
    # Grading
    score = Column(Float, nullable=True)
    max_score = Column(Float, nullable=True)
    feedback = Column(Text, nullable=True)
    is_graded = Column(Boolean, default=False)
    graded_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    
    # Status
    is_late = Column(Boolean, default=False)
    attempt_number = Column(Integer, default=1)
    
    # Timestamps
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
    graded_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    assignment = relationship("Assignment", back_populates="submissions")
    student = relationship("User", back_populates="assignments_submitted", foreign_keys=[student_id])
    grader = relationship("User", foreign_keys=[graded_by])
    
    def __repr__(self):
        return f"<AssignmentSubmission(id={self.id}, assignment_id={self.assignment_id}, student_id={self.student_id})>"
    
    @property
    def percentage_score(self):
        if self.score is not None and self.max_score is not None and self.max_score > 0:
            return (self.score / self.max_score) * 100
        return None

