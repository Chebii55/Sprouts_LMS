from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from database import Base

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=False)
    short_description = Column(String(500), nullable=True)
    
    # Course details
    teacher_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    category = Column(String(100), nullable=True)
    level = Column(String(50), nullable=True)  # Beginner, Intermediate, Advanced
    duration_weeks = Column(Integer, nullable=True)
    estimated_hours = Column(Float, nullable=True)
    
    # Course media
    thumbnail = Column(String(255), nullable=True)
    cover_image = Column(String(255), nullable=True)
    intro_video = Column(String(255), nullable=True)
    
    # Course settings
    is_published = Column(Boolean, default=False)
    is_free = Column(Boolean, default=True)
    price = Column(Float, default=0.0)
    max_students = Column(Integer, nullable=True)
    
    # Requirements and outcomes
    prerequisites = Column(Text, nullable=True)
    learning_outcomes = Column(Text, nullable=True)
    target_audience = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    published_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    teacher = relationship("User", back_populates="created_courses")
    lessons = relationship("Lesson", back_populates="course", cascade="all, delete-orphan")
    enrollments = relationship("Enrollment", back_populates="course")
    assignments = relationship("Assignment", back_populates="course")
    quizzes = relationship("Quiz", back_populates="course")
    announcements = relationship("Announcement", back_populates="course")
    certificates = relationship("Certificate", back_populates="course")
    
    def __repr__(self):
        return f"<Course(id={self.id}, title='{self.title}', teacher_id={self.teacher_id})>"
    
    @property
    def student_count(self):
        return len([e for e in self.enrollments if e.is_active])
    
    @property
    def lesson_count(self):
        return len(self.lessons)
    
    @property
    def is_full(self):
        if self.max_students is None:
            return False
        return self.student_count >= self.max_students

