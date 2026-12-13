from fastapi_template.api.routers.base import APIRouterCRUD
from fastapi_template.utils.field import Field

from app.api.depends.rules.base import Rule
from app.api.depends.rules.students import CreateStudentsRule, UpdateOrGetStudentsRule, GetStudentsByFilterRule
from app.api.depends.user import require_roles, require_profile_activity, create_profile_model, hash_password
from app.api.schemas.user import ProfilePayload, ProfileCreatePayload, ProfileFilterPayload, \
    ProfileUpdatePayload
from app.database import get_db
from app.database.crud.profile import profile_crud
from app.utils.enums import Role


router = APIRouterCRUD(ProfilePayload, profile_crud, get_db, prefix="/users")

can_create = [
    *require_roles(
        Rule(Role.admin),
        CreateStudentsRule(Role.instructor)
    ),
    require_profile_activity
]

can_read_all = [
    *require_roles(Rule(Role.admin)),
    require_profile_activity
]

can_read_or_update = [
    *require_roles(
        Rule(Role.admin),
        UpdateOrGetStudentsRule(Role.instructor)
    ),
    require_profile_activity
]

can_get_filtered = [
    *require_roles(
        Rule(Role.admin),
        GetStudentsByFilterRule(Role.instructor)
    ),
    require_profile_activity
]

"----------------------------------------------------------------------------------------------------------------------"

router.to_create(
    "/register",
    "register",
    ProfileCreatePayload,
    create_profile_model,
    dependencies=can_create
)

router.to_read_all(
    "/get",
    "get all",
    dependencies=can_read_all
)

router.to_read_filtered(
    "/get/filter",
    "get filtered",
    ProfileFilterPayload,
    dependencies=can_get_filtered
)

router.to_read_by_uuid(
    "/get_by/uuid",
    "get by uuid",
    dependencies=can_read_or_update
)

router.to_update_by_model(
    "/update",
    "update by model",
    ProfileUpdatePayload,
    dependencies=can_read_or_update
)

router.to_update_by_field(
    "/update/password",
    "update password",
    Field("hashed_password", str),
    value_dependency=hash_password,
    dependencies=can_read_or_update
)

router.to_update_by_field(
    "/change_activity",
    "change activity (soft delete/undelete)",
    Field("is_active", bool),
    dependencies=can_read_or_update
)

router.to_delete(
    "/delete/hard",
    "hard delete",
    dependencies=can_read_or_update
)

