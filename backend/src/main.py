"""Server main runtime."""

from app import app
from backend.routes.auth import router as AuthRouter
from backend.routes.register import router as RegisterRouter
from backend.routes.users import router as UsersRouter
from backend.routes.members import router as MembersRouter
from backend.routes.teams import router as TeamsRouter
from backend.routes.organizations import router as OrganizationsRouter


app.include_router(AuthRouter)
app.include_router(RegisterRouter)
app.include_router(UsersRouter)
app.include_router(MembersRouter)
app.include_router(TeamsRouter)
app.include_router(OrganizationsRouter)
