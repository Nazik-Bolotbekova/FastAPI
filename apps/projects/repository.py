from sqlalchemy.ext.asyncio import AsyncSession

from src.db.base import BaseRepository
from src.db.models import Project

from sqlalchemy import select
from typing import List


class ProjectRepository(BaseRepository[Project]):
    def __init__(self,session: AsyncSession):
        super().__init__(session, Project)

    async def get_all_projects(self) -> List[Project]:
        stmt = select(Project)
        res = await self.session.execute(stmt)
        return list(res.scalars().all())