# Import all models to ensure they are registered with SQLAlchemy
from .backend.app.models.user import User, UserRole
from .backend.app.models.course import Course
from .backend.app.models.lesson import Lesson
from .backend.app.models.enrollment import Enrollment, Progress
from .backend.app.models.assignment import Assignment, AssignmentSubmission, AssignmentType
from .backend.app.models.quiz import Quiz, QuizQuestion, QuizAttempt, QuizAnswer, QuestionType
from .backend.app.models.extras import (
    Announcement, AnnouncementType,
    Certificate,
    Badge, UserBadge, BadgeType,
    Notification
)

# Export all models
__all__ = [
    "User", "UserRole",
    "Course",
    "Lesson",
    "Enrollment", "Progress",
    "Assignment", "AssignmentSubmission", "AssignmentType",
    "Quiz", "QuizQuestion", "QuizAttempt", "QuizAnswer", "QuestionType",
    "Announcement", "AnnouncementType",
    "Certificate",
    "Badge", "UserBadge", "BadgeType",
    "Notification"
]

