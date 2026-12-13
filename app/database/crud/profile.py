from fastapi_template.database.crud.base import MultiBaseCRUD

from app.database.models.profile import (
    StudentORM, InstructorORM, AdminORM, RegistrarORM, FinanceManagerORM, FacilityManagerORM
)
from app.utils.enums import Role


profile_crud = MultiBaseCRUD("role", {
    Role.student: StudentORM,
    Role.instructor: InstructorORM,
    Role.admin: AdminORM,
    Role.registrar: RegistrarORM,
    Role.finance_manager: FinanceManagerORM,
    Role.facility_manager: FacilityManagerORM,
})