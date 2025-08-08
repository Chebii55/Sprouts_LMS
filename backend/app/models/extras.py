from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from database import Base

class AnnouncementType(enum.Enum):
    GENERAL = "general"
    COURSE = "course"
    SYSTEM = "system"
    URGENT = "urgent"

class Announcement(Base):
    __tablename__ = "announcements"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    announcement_type = Column(String(50), default=AnnouncementType.GENERAL.value)
    
    # Targeting
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=True)  # Course-specific announcement
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Settings
    is_published = Column(Boolean, default=True)
    is_pinned = Column(Boolean, default=False)
    expires_at = Column(DateTime(timezone=True), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    course = relationship("Course", back_populates="announcements")
    author = relationship("User")
    
    def __repr__(self):
        return f"<Announcement(id={self.id}, title='{self.title}', type='{self.announcement_type}')>"

class Certificate(Base):
    __tablename__ = "certificates"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    
    # Certificate details
    certificate_number = Column(String(100), unique=True, nullable=False)
    template_name = Column(String(100), default="default")
    
    # Verification
    verification_code = Column(String(100), unique=True, nullable=False)
    is_verified = Column(Boolean, default=True)
    
    # Timestamps
    issued_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    student = relationship("User", back_populates="certificates")
    course = relationship("Course", back_populates="certificates")
    
    def __repr__(self):
        return f"<Certificate(id={self.id}, student_id={self.student_id}, course_id={self.course_id})>"

class BadgeType(enum.Enum):
    COURSE_COMPLETION = "course_completion"
    PERFECT_SCORE = "perfect_score"
    EARLY_BIRD = "early_bird"
    CONSISTENT_LEARNER = "consistent_learner"
    HELPFUL_PEER = "helpful_peer"
    FAST_LEARNER = "fast_learner"

class Badge(Base):
    __tablename__ = "badges"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    badge_type = Column(String(50), nullable=False)
    icon_url = Column(String(255), nullable=True)
    
    # Badge criteria
    criteria = Column(Text, nullable=True)  # JSON criteria for earning the badge
    points_value = Column(Integer, default=10)
    
    # Settings
    is_active = Column(Boolean, default=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user_badges = relationship("UserBadge", back_populates="badge")
    
    def __repr__(self):
        return f"<Badge(id={self.id}, name='{self.name}', type='{self.badge_type}')>"

class UserBadge(Base):
    __tablename__ = "user_badges"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    badge_id = Column(Integer, ForeignKey("badges.id"), nullable=False)
    
    # Award details
    reason = Column(Text, nullable=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=True)  # If badge is course-related
    
    # Timestamps
    earned_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User")
    badge = relationship("Badge", back_populates="user_badges")
    course = relationship("Course")
    
    def __repr__(self):
        return f"<UserBadge(id={self.id}, user_id={self.user_id}, badge_id={self.badge_id})>"

class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    
    # Notification details
    notification_type = Column(String(50), nullable=False)  # assignment, quiz, announcement, etc.
    related_id = Column(Integer, nullable=True)  # ID of related object
    action_url = Column(String(255), nullable=True)  # URL to navigate to
    
    # Status
    is_read = Column(Boolean, default=False)
    is_sent = Column(Boolean, default=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    read_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("User")
    
    def __repr__(self):
        return f"<Notification(id={self.id}, user_id={self.user_id}, type='{self.notification_type}')>"

