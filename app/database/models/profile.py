from uuid import UUID

from fastapi_template.database.models.user import UserORM
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.utils.enums import Role


class ProfileORM(UserORM):
    __abstract__ = True

    uuid: Mapped[UUID] = mapped_column(ForeignKey("users.uuid"), primary_key=True)
    first_name: Mapped[str] = mapped_column()
    last_name: Mapped[str] = mapped_column()


class StudentORM(ProfileORM):
    student_number: Mapped[str] = mapped_column()
    enrollment_year: Mapped[int] = mapped_column()
    program_uuid: Mapped[UUID] = mapped_column(ForeignKey("programs.uuid"))
    advisor_uuid: Mapped[UUID] = mapped_column(ForeignKey("instructors.uuid"))

    __mapper_args__ = {
        "polymorphic_identity": Role.student.value
    }


class InstructorORM(ProfileORM):
    title: Mapped[str] = mapped_column()
    department_uuid: Mapped[UUID] = mapped_column(ForeignKey("departments.uuid"))

    __mapper_args__ = {
        "polymorphic_identity": Role.instructor.value
    }


class AdminORM(ProfileORM):
    __mapper_args__ = {
        "polymorphic_identity": Role.admin.value
    }


class RegistrarORM(ProfileORM):
    __mapper_args__ = {
        "polymorphic_identity": Role.registrar.value
    }


class FinanceManagerORM(ProfileORM):
    __mapper_args__ = {
        "polymorphic_identity": Role.finance_manager.value
    }


class FacilityManagerORM(ProfileORM):
    __mapper_args__ = {
        "polymorphic_identity": Role.facility_manager.value
    }