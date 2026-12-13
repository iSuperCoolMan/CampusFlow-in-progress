from fastapi_template.api.routers.base import APIRouterCRUD

from app.api.depends.rules.base import Rule
from app.api.depends.user import require_roles, require_profile_activity
from app.api.schemas.academic import Course
from app.api.schemas.core import Campus, CampusFilter, CampusUpdate
from app.database import get_db
from app.database.crud.academic import course_crud
from app.utils.enums import Role


router = APIRouterCRUD(Course, course_crud, get_db, prefix="/course")

can_create_or_update = [
    *require_roles(
        Rule(Role.admin),
        Rule(Role.instructor)
    ),
    require_profile_activity
]

can_read = [require_profile_activity]

"----------------------------------------------------------------------------------------------------------------------"

router.to_create(
    "/create",
    "create",
    Campus,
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
    CampusFilter,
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
    CampusUpdate,
    dependencies=can_create_or_update
)

router.to_delete(
    "/delete",
    "hard delete",
    dependencies=can_create_or_update
)

