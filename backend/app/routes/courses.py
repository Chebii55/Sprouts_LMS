from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Optional
import math
from datetime import datetime

from database import get_db
from models.user import User, UserRole
from models.course import Course
from models.enrollment import Enrollment, Progress
from models.lesson import Lesson
from schemas.course import (
    CourseCreate, CourseUpdate, CourseResponse, CourseDetail, CourseList, CourseStats,
    EnrollmentCreate, EnrollmentResponse, StudentProgress
)
from schemas.user import UserProfile
from services.auth import AuthService, get_teacher_or_admin, get_admin_user

router = APIRouter()

@router.get("/", response_model=CourseList)
async def get_courses(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    category: Optional[str] = None,
    level: Optional[str] = None,
    is_published: Optional[bool] = None,
    is_free: Optional[bool] = None,
    search: Optional[str] = None,
    teacher_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Get list of courses with filtering and pagination"""
    
    query = db.query(Course)
    
    # Apply filters
    if category:
        query = query.filter(Course.category == category)
    
    if level:
        query = query.filter(Course.level == level)
    
    if is_published is not None:
        query = query.filter(Course.is_published == is_published)
    
    if is_free is not None:
        query = query.filter(Course.is_free == is_free)
    
    if teacher_id:
        query = query.filter(Course.teacher_id == teacher_id)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            (Course.title.ilike(search_term)) |
            (Course.description.ilike(search_term)) |
            (Course.short_description.ilike(search_term))
        )
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * per_page
    courses = query.offset(offset).limit(per_page).all()
    
    # Calculate pagination info
    pages = math.ceil(total / per_page)
    
    # Convert to response format
    course_responses = []
    for course in courses:
        course_response = CourseResponse.from_orm(course)
        course_response.student_count = course.student_count
        course_response.lesson_count = course.lesson_count
        course_responses.append(course_response)
    
    return CourseList(
        courses=course_responses,
        total=total,
        page=page,
        per_page=per_page,
        pages=pages
    )

@router.get("/stats", response_model=CourseStats)
async def get_course_stats(
    current_user: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get course statistics (Admin only)"""
    
    total_courses = db.query(Course).count()
    published_courses = db.query(Course).filter(Course.is_published == True).count()
    draft_courses = db.query(Course).filter(Course.is_published == False).count()
    free_courses = db.query(Course).filter(Course.is_free == True).count()
    paid_courses = db.query(Course).filter(Course.is_free == False).count()
    total_enrollments = db.query(Enrollment).filter(Enrollment.is_active == True).count()
    
    return CourseStats(
        total_courses=total_courses,
        published_courses=published_courses,
        draft_courses=draft_courses,
        free_courses=free_courses,
        paid_courses=paid_courses,
        total_enrollments=total_enrollments,
        average_rating=0.0  # TODO: Implement rating system
    )

@router.post("/", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
async def create_course(
    course_data: CourseCreate,
    current_user: User = Depends(get_teacher_or_admin),
    db: Session = Depends(get_db)
):
    """Create a new course (Teacher/Admin only)"""
    
    new_course = Course(
        title=course_data.title,
        description=course_data.description,
        short_description=course_data.short_description,
        teacher_id=current_user.id,
        category=course_data.category,
        level=course_data.level,
        duration_weeks=course_data.duration_weeks,
        estimated_hours=course_data.estimated_hours,
        thumbnail=course_data.thumbnail,
        cover_image=course_data.cover_image,
        intro_video=course_data.intro_video,
        is_free=course_data.is_free,
        price=course_data.price,
        max_students=course_data.max_students,
        prerequisites=course_data.prerequisites,
        learning_outcomes=course_data.learning_outcomes,
        target_audience=course_data.target_audience
    )
    
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    
    course_response = CourseResponse.from_orm(new_course)
    course_response.student_count = 0
    course_response.lesson_count = 0
    
    return course_response

@router.get("/{course_id}", response_model=CourseDetail)
async def get_course(
    course_id: int,
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get course details"""
    
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    # Check if user can access this course
    if not course.is_published and course.teacher_id != current_user.id and not current_user.is_admin():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Course not available"
        )
    
    # Get teacher information
    teacher = db.query(User).filter(User.id == course.teacher_id).first()
    teacher_info = {
        "id": teacher.id,
        "username": teacher.username,
        "full_name": teacher.full_name,
        "profile_picture": teacher.profile_picture
    }
    
    # Get lessons
    lessons = db.query(Lesson).filter(Lesson.course_id == course_id).order_by(Lesson.order_index).all()
    lesson_list = []
    for lesson in lessons:
        lesson_dict = {
            "id": lesson.id,
            "title": lesson.title,
            "description": lesson.description,
            "order_index": lesson.order_index,
            "module_name": lesson.module_name,
            "is_published": lesson.is_published,
            "is_free_preview": lesson.is_free_preview,
            "estimated_duration": lesson.estimated_duration,
            "video_duration": lesson.video_duration
        }
        lesson_list.append(lesson_dict)
    
    course_detail = CourseDetail.from_orm(course)
    course_detail.teacher = teacher_info
    course_detail.lessons = lesson_list
    course_detail.student_count = course.student_count
    course_detail.lesson_count = course.lesson_count
    
    return course_detail

@router.put("/{course_id}", response_model=CourseResponse)
async def update_course(
    course_id: int,
    course_data: CourseUpdate,
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update course (Teacher/Admin only)"""
    
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    # Check permissions
    if course.teacher_id != current_user.id and not current_user.is_admin():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    # Update course fields
    update_data = course_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        if field == "is_published" and value and not course.is_published:
            # Set published_at when publishing for the first time
            setattr(course, "published_at", datetime.utcnow())
        setattr(course, field, value)
    
    db.commit()
    db.refresh(course)
    
    course_response = CourseResponse.from_orm(course)
    course_response.student_count = course.student_count
    course_response.lesson_count = course.lesson_count
    
    return course_response

@router.delete("/{course_id}")
async def delete_course(
    course_id: int,
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Delete course (Teacher/Admin only)"""
    
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    # Check permissions
    if course.teacher_id != current_user.id and not current_user.is_admin():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    # Check if course has enrollments
    enrollment_count = db.query(Enrollment).filter(
        Enrollment.course_id == course_id,
        Enrollment.is_active == True
    ).count()
    
    if enrollment_count > 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete course with active enrollments"
        )
    
    db.delete(course)
    db.commit()
    
    return {"message": "Course deleted successfully"}

@router.post("/{course_id}/enroll", response_model=EnrollmentResponse)
async def enroll_in_course(
    course_id: int,
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Enroll in a course"""
    
    # Check if course exists and is published
    course = db.query(Course).filter(
        Course.id == course_id,
        Course.is_published == True
    ).first()
    
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found or not available"
        )
    
    # Check if course is full
    if course.is_full:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course is full"
        )
    
    # Check if already enrolled
    existing_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == course_id
    ).first()
    
    if existing_enrollment:
        if existing_enrollment.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Already enrolled in this course"
            )
        else:
            # Reactivate enrollment
            existing_enrollment.is_active = True
            db.commit()
            return EnrollmentResponse.from_orm(existing_enrollment)
    
    # Create new enrollment
    new_enrollment = Enrollment(
        student_id=current_user.id,
        course_id=course_id
    )
    
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    
    return EnrollmentResponse.from_orm(new_enrollment)

@router.delete("/{course_id}/unenroll")
async def unenroll_from_course(
    course_id: int,
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Unenroll from a course"""
    
    enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == course_id,
        Enrollment.is_active == True
    ).first()
    
    if not enrollment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found"
        )
    
    enrollment.is_active = False
    db.commit()
    
    return {"message": "Successfully unenrolled from course"}

@router.get("/{course_id}/enrollments", response_model=List[EnrollmentResponse])
async def get_course_enrollments(
    course_id: int,
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get course enrollments (Teacher/Admin only)"""
    
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    # Check permissions
    if course.teacher_id != current_user.id and not current_user.is_admin():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    enrollments = db.query(Enrollment).filter(
        Enrollment.course_id == course_id,
        Enrollment.is_active == True
    ).all()
    
    return [EnrollmentResponse.from_orm(enrollment) for enrollment in enrollments]

@router.get("/my/enrollments", response_model=List[StudentProgress])
async def get_my_enrollments(
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get current user's course enrollments and progress"""
    
    enrollments = db.query(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.is_active == True
    ).all()
    
    progress_list = []
    for enrollment in enrollments:
        course = enrollment.course
        total_lessons = len(course.lessons)
        
        progress = StudentProgress(
            course_id=course.id,
            course_title=course.title,
            completion_percentage=enrollment.completion_percentage,
            lessons_completed=enrollment.lessons_completed,
            total_lessons=total_lessons,
            time_spent=enrollment.total_time_spent,
            last_accessed=enrollment.last_accessed,
            is_completed=enrollment.is_completed
        )
        progress_list.append(progress)
    
    return progress_list

