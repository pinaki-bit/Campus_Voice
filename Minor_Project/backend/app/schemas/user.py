from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class LoginRequest(BaseModel):
    username: str
    password: str
    expected_role: Optional[str] = Field(None, description="Optional portal role selected in login form")

class StudentSignupRequest(BaseModel):
    full_name: str = Field(..., min_length=2, description="Student's official name")
    student_id: str = Field(..., min_length=3, description="University Roll / Enrollment Number")
    department_name: str = Field(..., description="Academic Department e.g. Computer Science")
    semester: Optional[str] = Field("1st Semester", description="Current Semester")
    email: str = Field(..., description="Campus or personal email")
    contact: Optional[str] = Field(None, description="Contact number")
    password: str = Field(..., min_length=4, description="Account password")

class AdminSignupRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100, description="Administrator's full name")
    username: str = Field(..., min_length=3, max_length=50, description="Unique Admin login username/ID")
    department_name: Optional[str] = Field("University Administration", max_length=100, description="Office or designation")
    email: str = Field(..., min_length=5, max_length=100, description="Official university email")
    contact: Optional[str] = Field(None, max_length=50, description="Office or contact number")
    password: str = Field(..., min_length=4, max_length=100, description="Account password")
    admin_code: Optional[str] = Field(None, description="Authorization code when required by server configuration")

class DepartmentStaffCreateRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100, description="Staff member full name and designation")
    username: str = Field(..., min_length=3, max_length=50, description="Unique staff login username/ID")
    department_name: str = Field(..., description="Assigned department queue")
    email: Optional[str] = Field(None, max_length=100, description="Official campus email")
    contact: Optional[str] = Field(None, max_length=50, description="Extension or phone")
    password: str = Field(..., min_length=4, max_length=100, description="Staff account password")

class UserResponse(BaseModel):
    id: int
    username: str
    full_name: str
    role: str
    department_name: Optional[str] = None
    student_id: Optional[str] = None
    semester: Optional[str] = None
    email: Optional[str] = None
    contact: Optional[str] = None
    avatar_url: Optional[str] = None

class AvatarUpdateRequest(BaseModel):
    avatar_url: Optional[str] = Field(None, description="Data URL of uploaded profile photo, or null to clear")

class LoginResponse(BaseModel):
    success: bool
    message: str
    user: Optional[UserResponse] = None
    redirect_url: str
    access_token: Optional[str] = None
