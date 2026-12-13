from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from ..utils.settings import *
from .routers.auth import router as auth_router
from .routers.profile import router as profile_router
from .routers.core.program import router as program_router
from .routers.core.department import router as department_router
from .routers.core.university import router as university_router
from .routers.core.campus import router as campus_router
from .routers.academic.course import router as course_router


app = FastAPI(
    title="CampusFlow",
    openapi_prefix="/api/v1"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Не рекомендуется в продакшене
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(profile_router)

app.include_router(program_router)
app.include_router(university_router)
app.include_router(department_router)
app.include_router(campus_router)

app.include_router(course_router)