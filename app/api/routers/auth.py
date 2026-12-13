from fastapi_template.api.routers.auth import AuthAPIRouterCRUD
from fastapi_template.utils.enums import SSOMethodName
from fastapi_template.utils.field import Field

from app.api.depends.user import require_profile_activity, hash_password
from app.api.schemas.user import ProfilePayload, ProfileUpdatePayload
from app.database import get_db
from app.database.crud.profile import profile_crud


router = AuthAPIRouterCRUD(ProfilePayload, profile_crud, get_db, prefix="/user")

router.to_login()

router.to_self_update_by_model(
    "/update",
    "update by model",
    ProfileUpdatePayload,
    dependencies=[require_profile_activity]
)

router.to_self_update_by_field(
    "/update/password",
    "update password",
    Field("hashed_password", str),
    value_dependency=hash_password,
    dependencies=[require_profile_activity]
)

router.to_email()
router.to_sso(SSOMethodName.google)
router.to_sso(SSOMethodName.facebook)

router.to_self_update_by_field(
    "/change_activity",
    "change activity (delete/undelete)",
    Field("is_active", bool)
)