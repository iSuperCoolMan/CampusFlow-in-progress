from fastapi_template.database.crud.base import BaseCRUD

from app.database.models.core import UniversityORM, CampusORM, DepartmentORM, ProgramORM


university_crud = BaseCRUD(UniversityORM)
campus_crud = BaseCRUD(CampusORM)
department_crud = BaseCRUD(DepartmentORM)
program_crud = BaseCRUD(ProgramORM)