from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
import math

from database import get_db
from models.user import User, UserRole
from schemas.user import UserResponse, UserUpdate, UserList, UserStats, UserProfile
from services.auth import AuthService, get_admin_user, get_teacher_or_admin

router = APIRouter()

@router.get("/", response_model=UserList)
async def get_users(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    role: Optional[UserRole] = None,
    search: Optional[str] = None,
    is_active: Optional[bool] = None,
    current_user: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get list of users (Admin only)"""
    
    query = db.query(User)
    
    # Apply filters
    if role:
        query = query.filter(User.role == role)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            (User.first_name.ilike(search_term)) |
            (User.last_name.ilike(search_term)) |
            (User.email.ilike(search_term)) |
            (User.username.ilike(search_term))
        )
    
    if is_active is not None:
        query = query.filter(User.is_active == is_active)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * per_page
    users = query.offset(offset).limit(per_page).all()
    
    # Calculate pagination info
    pages = math.ceil(total / per_page)
    
    return UserList(
        users=[UserResponse.from_orm(user) for user in users],
        total=total,
        page=page,
        per_page=per_page,
        pages=pages
    )

@router.get("/stats", response_model=UserStats)
async def get_user_stats(
    current_user: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Get user statistics (Admin only)"""
    
    # Get current month start
    from datetime import datetime, timedelta
    current_month_start = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    
    # Count users by role
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.is_active == True).count()
    students = db.query(User).filter(User.role == UserRole.STUDENT).count()
    teachers = db.query(User).filter(User.role == UserRole.TEACHER).count()
    admins = db.query(User).filter(User.role == UserRole.ADMIN).count()
    parents = db.query(User).filter(User.role == UserRole.PARENT).count()
    new_users_this_month = db.query(User).filter(User.created_at >= current_month_start).count()
    
    return UserStats(
        total_users=total_users,
        active_users=active_users,
        students=students,
        teachers=teachers,
        admins=admins,
        parents=parents,
        new_users_this_month=new_users_this_month
    )

@router.get("/{user_id}", response_model=UserProfile)
async def get_user(
    user_id: int,
    current_user: User = Depends(get_teacher_or_admin),
    db: Session = Depends(get_db)
):
    """Get user by ID (Teacher/Admin only)"""
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserProfile.from_orm(user)

@router.put("/{user_id}", response_model=UserProfile)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update user profile"""
    
    # Users can only update their own profile, unless they're admin
    if user_id != current_user.id and not current_user.is_admin():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Update user fields
    update_data = user_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    
    return UserProfile.from_orm(user)

@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    current_user: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Delete user (Admin only)"""
    
    if user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    db.delete(user)
    db.commit()
    
    return {"message": "User deleted successfully"}

@router.post("/{user_id}/activate")
async def activate_user(
    user_id: int,
    current_user: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Activate user account (Admin only)"""
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user.is_active = True
    db.commit()
    
    return {"message": "User activated successfully"}

@router.post("/{user_id}/deactivate")
async def deactivate_user(
    user_id: int,
    current_user: User = Depends(get_admin_user),
    db: Session = Depends(get_db)
):
    """Deactivate user account (Admin only)"""
    
    if user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot deactivate your own account"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user.is_active = False
    db.commit()
    
    return {"message": "User deactivated successfully"}

@router.get("/teachers/list", response_model=List[UserProfile])
async def get_teachers(
    current_user: User = Depends(AuthService.get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get list of teachers"""
    
    teachers = db.query(User).filter(
        User.role == UserRole.TEACHER,
        User.is_active == True
    ).all()
    
    return [UserProfile.from_orm(teacher) for teacher in teachers]

@router.get("/students/list", response_model=List[UserProfile])
async def get_students(
    current_user: User = Depends(get_teacher_or_admin),
    db: Session = Depends(get_db)
):
    """Get list of students (Teacher/Admin only)"""
    
    students = db.query(User).filter(
        User.role == UserRole.STUDENT,
        User.is_active == True
    ).all()
    
    return [UserProfile.from_orm(student) for student in students]

