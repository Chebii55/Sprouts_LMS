from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base

class Enrollment(Base):
    __tablename__ = "enrollments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    
    # Enrollment status
    is_active = Column(Boolean, default=True)
    is_completed = Column(Boolean, default=False)
    completion_percentage = Column(Float, default=0.0)
    
    # Progress tracking
    current_lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=True)
    lessons_completed = Column(Integer, default=0)
    total_time_spent = Column(Float, default=0.0)  # Total time in minutes
    
    # Timestamps
    enrolled_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    last_accessed = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    student = relationship("User", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
    current_lesson = relationship("Lesson", foreign_keys=[current_lesson_id])
    
    def __repr__(self):
        return f"<Enrollment(id={self.id}, student_id={self.student_id}, course_id={self.course_id})>"
    
    def update_progress(self):
        """Update completion percentage based on completed lessons"""
        if self.course and self.course.lessons:
            total_lessons = len(self.course.lessons)
            if total_lessons > 0:
                self.completion_percentage = (self.lessons_completed / total_lessons) * 100
                if self.completion_percentage >= 100:
                    self.is_completed = True
                    if not self.completed_at:
                        self.completed_at = func.now()

class Progress(Base):
    __tablename__ = "progress"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)
    
    # Progress details
    is_completed = Column(Boolean, default=False)
    time_spent = Column(Float, default=0.0)  # Time spent in minutes
    progress_percentage = Column(Float, default=0.0)  # For video progress
    
    # Timestamps
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    last_accessed = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    student = relationship("User", back_populates="progress_records")
    lesson = relationship("Lesson", back_populates="progress_records")
    
    def __repr__(self):
        return f"<Progress(id={self.id}, student_id={self.student_id}, lesson_id={self.lesson_id})>"

