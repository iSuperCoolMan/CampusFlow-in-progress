from dataclasses import dataclass, field
from typing import Type

from fastapi import HTTPException, status

from app.api.schemas.user import User
from app.utils.enums import Role


@dataclass
class Rule:
    role: Role


    async def check(self, *args, **kwargs) -> None:
        pass


    def is_applicable(self, user: User) -> bool:
        return user.role != self.role


    def forbid(self, detail: str) -> None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail
        )
