from fastapi_template.api.routers.base import APIRouterCRUD

from app.api.depends.rules.base import Rule
from app.api.depends.user import require_roles, require_profile_activity
from app.api.schemas.core import Department, DepartmentFilter, DepartmentUpdate
from app.database import get_db
from app.database.crud.core import department_crud
from app.utils.enums import Role


router = APIRouterCRUD(Department, department_crud, get_db, prefix="/department")

can_create_or_update = [
    *require_roles(
        Rule(Role.admin),
    ),
    require_profile_activity
]

can_read = [require_profile_activity]

"----------------------------------------------------------------------------------------------------------------------"

router.to_create(
    "/create",
    "create",
    Department,
    dependencies=can_create_or_update
)

router.to_read_all(
    "/get",
    "get all",
    dependencies=can_read
)

router.to_read_filtered(
    "/get/filter",
    "get filtered",
    DepartmentFilter,
    dependencies=can_read
)

router.to_read_by_uuid(
    "/get_by/uuid",
    "get by uuid",
    dependencies=can_read
)

router.to_update_by_model(
    "/update",
    "update by model",
    DepartmentUpdate,
    dependencies=can_create_or_update
)

router.to_delete(
    "/delete",
    "hard delete",
    dependencies=can_create_or_update
)

