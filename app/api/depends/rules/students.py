from uuid import UUID

from fastapi import Body, Depends, Query
from fastapi_template.api.core.user import get_current_user
from fastapi_template.database.crud.user import user_crud
from fastapi_template.settings import AccessTokenSettings

from app.api.depends.rules.base import Rule
from app.api.schemas.user import ProfileCreatePayload, ProfileFilterPayload, User
from app.database import get_db
from app.utils.enums import Role


class CreateStudentsRule(Rule):
    async def check(
            self,
            payload: ProfileCreatePayload | list[ProfileCreatePayload] = Body(...),
            user: User = Depends(get_current_user(user_crud, AccessTokenSettings.get_instance(), get_db))
    ):
        if not self.is_applicable(user):
            return

        items = payload if isinstance(payload, list) else [payload]

        for item in items:
            if item.role != Role.student or item.instructor_uuid != user.uuid:
                self.forbid("Инструктор может регистрировать только своих студентов.")


class UpdateOrGetStudentsRule(Rule):
    default_detail = "Инструктор может управлять только привязанными к нему студентами."


    async def check(
            self,
            uuids: list[UUID] = Query(...),
            user: User = Depends(get_current_user(user_crud, AccessTokenSettings.get_instance(), get_db))
    ) -> None:
        if not self.is_applicable(user):
            return

        if not set(uuids).issubset(set(user.students_uuids)):
            self.forbid("Инструктор может управлять только привязанными к нему студентами.")


class GetStudentsByFilterRule(Rule):
    async def check(
            self,
            filters: ProfileFilterPayload = Body(...),
            user: User = Depends(get_current_user(user_crud, AccessTokenSettings.get_instance(), get_db))
    ) -> None:
        if not self.is_applicable(user):
            return

        if filters.role != Role.student:
            self.forbid("Инструктор может управлять только привязанными к нему студентами.")

        if filters.advisor_uuid != user.uuid:
            self.forbid("Инструктор может управлять только привязанными к нему студентами.")