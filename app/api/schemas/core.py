from uuid import UUID

from fastapi_template.api.schemas.base import FilterModel, UpdateModel

from app.api.schemas.base import BaseModelWithUUID, BaseModelWithUUIDNull
from app.utils.annotations import established_year_annotation
from app.utils.literals import program_level


class University(BaseModelWithUUID):
    name: str
    country: str
    established_year: established_year_annotation


class UniversityNull(BaseModelWithUUIDNull):
    name: str | None = None
    country: str | None = None
    established_year: established_year_annotation | None = None


class UniversityUpdate(UniversityNull, UpdateModel): pass
class UniversityFilter(UniversityNull, FilterModel): pass


"----------------------------------------------------------------------------------------------------------------------"


class Campus(BaseModelWithUUID):
    name: str
    university_uuid: UUID
    location: str
    timezone: str


class CampusNull(BaseModelWithUUIDNull):
    name: str | None = None
    university_uuid: UUID | None = None
    location: str | None = None
    timezone: str | None = None


class CampusUpdate(CampusNull, UpdateModel): pass
class CampusFilter(CampusNull, FilterModel): pass


"----------------------------------------------------------------------------------------------------------------------"


class Department(BaseModelWithUUID):
    name: str
    campus_uuid: UUID
    code: str


class DepartmentNull(BaseModelWithUUIDNull):
    name: str | None = None
    campus_uuid: UUID | None = None
    code: str | None = None


class DepartmentUpdate(DepartmentNull, UpdateModel): pass
class DepartmentFilter(DepartmentNull, FilterModel): pass


"----------------------------------------------------------------------------------------------------------------------"


class Program(BaseModelWithUUID):
    name: str
    department_uuid: UUID
    code: str
    level: program_level
    duration_years: int


class ProgramNull(BaseModelWithUUIDNull):
    name: str | None = None
    department_uuid: UUID | None = None
    code: str | None = None
    level: program_level | None = None
    duration_years: int | None = None


class ProgramUpdate(ProgramNull, UpdateModel): pass
class ProgramFilter(ProgramNull, FilterModel): pass