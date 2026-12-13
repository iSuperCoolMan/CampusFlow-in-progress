from abc import ABC
from typing import Union, Literal, Annotated
from uuid import UUID

from fastapi_template.api.schemas.base import FilterModel
from fastapi_template.api.schemas.user import UserCreateGeneric, UserUpdateGeneric, UserGeneric
from pydantic import BaseModel, Field

from app.utils.enums import Role


class UserCreate(UserCreateGeneric[Role]): pass
class UserUpdate(UserUpdateGeneric[Role]): pass
class User(UserGeneric[Role]): pass
class UserFilter(UserUpdate, FilterModel): pass


"----------------------------------------------------------------------------------------------------------------------"


class Profile(ABC, BaseModel):
    first_name: str
    last_name: str


class ProfileNull(ABC, BaseModel):
    first_name: str | None = None
    last_name: str | None = None


"----------------------------------------------------------------------------------------------------------------------"


class StudentBase(ABC, BaseModel):
    role: Literal[Role.student] = Role.student.value
    student_number: int
    enrollment_year: int
    advisor_uuid: UUID


class StudentBaseNull(ABC, BaseModel):
    role: Literal[Role.student] = Role.student.value
    student_number: int | None = None
    enrollment_year: int | None = None
    advisor_uuid: UUID | None = None


class Student(StudentBase, User, Profile): pass
class StudentCreate(StudentBase, UserCreate, Profile): pass
class StudentUpdate(StudentBaseNull, UserUpdate, ProfileNull): pass
class StudentFilter(StudentBaseNull, UserFilter, ProfileNull): pass


"----------------------------------------------------------------------------------------------------------------------"


class InstructorBase(ABC, BaseModel):
    role: Literal[Role.instructor] = Role.instructor.value
    title: str
    department_uuid: UUID


class InstructorBaseNull(ABC, BaseModel):
    role: Literal[Role.instructor] = Role.instructor.value
    title: str | None = None
    department_uuid: UUID | None = None


class Instructor(InstructorBase, User, Profile): pass
class InstructorCreate(InstructorBase, UserCreate, Profile): pass
class InstructorUpdate(InstructorBaseNull, UserUpdate, ProfileNull): pass
class InstructorFilter(InstructorBaseNull, UserFilter, ProfileNull): pass


"----------------------------------------------------------------------------------------------------------------------"


class AdminBase(ABC, BaseModel):
    role: Literal[Role.admin] = Role.admin.value


class Admin(AdminBase, User, Profile): pass
class AdminCreate(AdminBase, UserCreate, Profile): pass
class AdminUpdate(AdminBase, UserUpdate, ProfileNull): pass
class AdminFilter(AdminBase, UserFilter, ProfileNull): pass


"----------------------------------------------------------------------------------------------------------------------"


class RegistrarBase(ABC, BaseModel):
    role: Literal[Role.registrar] = Role.registrar.value


class Registrar(RegistrarBase, User, Profile): pass
class RegistrarCreate(RegistrarBase, UserCreate, Profile): pass
class RegistrarUpdate(RegistrarBase, UserUpdate, ProfileNull): pass
class RegistrarFilter(RegistrarBase, UserFilter, ProfileNull): pass


"----------------------------------------------------------------------------------------------------------------------"


class FinanceManagerBase(ABC, BaseModel):
    role: Literal[Role.finance_manager] = Role.finance_manager.value


class FinanceManager(FinanceManagerBase, User, Profile): pass
class FinanceManagerCreate(FinanceManagerBase, UserCreate, Profile): pass
class FinanceManagerUpdate(FinanceManagerBase, UserUpdate, ProfileNull): pass
class FinanceManagerFilter(FinanceManagerBase, UserFilter, ProfileNull): pass


"----------------------------------------------------------------------------------------------------------------------"


class FacilityManagerBase(ABC, BaseModel):
    role: Literal[Role.facility_manager] = Role.facility_manager.value


class FacilityManager(FacilityManagerBase, User, Profile): pass
class FacilityManagerCreate(FacilityManagerBase, UserCreate, Profile): pass
class FacilityManagerUpdate(FacilityManagerBase, UserUpdate, ProfileNull): pass
class FacilityManagerFilter(FacilityManagerBase, UserFilter, ProfileNull): pass


"----------------------------------------------------------------------------------------------------------------------"


ProfileUnion = Union[
    Student, Instructor, Admin, Registrar, FinanceManager, FacilityManager
]

ProfileCreateUnion = Union[
    StudentCreate, InstructorCreate, AdminCreate, RegistrarCreate, FinanceManagerCreate, FacilityManagerCreate
]

ProfileUpdateUnion = Union[
    StudentUpdate, InstructorUpdate, AdminUpdate, RegistrarUpdate, FinanceManagerUpdate, FacilityManagerUpdate
]

ProfileFilterUnion = Union[
    StudentFilter, InstructorFilter, AdminFilter, RegistrarFilter, FinanceManagerFilter, FacilityManagerFilter
]

ProfilePayload = Annotated[ProfileUnion, Field(discriminator="role")]
ProfileCreatePayload = Annotated[ProfileCreateUnion, Field(discriminator="role")]
ProfileUpdatePayload = Annotated[ProfileUpdateUnion, Field(discriminator="role")]
ProfileFilterPayload = Annotated[ProfileFilterUnion, Field(discriminator="role")]

profile_model_map = {
    Role.student: Student,
    Role.instructor: Instructor,
    Role.admin: Admin,
    Role.registrar: RegistrarBase,
    Role.finance_manager: FinanceManagerBase,
    Role.facility_manager: FacilityManagerBase,
}