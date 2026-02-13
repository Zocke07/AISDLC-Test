"""
ZT-AISDLC Database Manager
===========================
PostgreSQL database operations for artifact metadata.
Includes retry logic and connection pooling optimization.
"""

import asyncio
import os
from datetime import datetime, timezone
from typing import Optional, List
import structlog
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, DateTime, Float, Text, Boolean, select, event
from sqlalchemy.pool import NullPool, QueuePool

from config import Settings

logger = structlog.get_logger()


class Base(DeclarativeBase):
    pass


class ArtifactRecord(Base):
    """SQLAlchemy model for artifact storage."""
    __tablename__ = "artifacts"
    
    artifact_id: Mapped[str] = mapped_column(String(50), primary_key=True)
    artifact_type: Mapped[str] = mapped_column(String(50))
    content_hash: Mapped[str] = mapped_column(String(64))
    creator_subject_id: Mapped[str] = mapped_column(String(256))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    edge_node_origin: Mapped[str] = mapped_column(String(100))
    trust_score_at_creation: Mapped[float] = mapped_column(Float)
    signature: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    parent_artifact_id: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    metadata_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class SubjectRecord(Base):
    """SQLAlchemy model for subject tracking."""
    __tablename__ = "subjects"
    
    subject_id: Mapped[str] = mapped_column(String(256), primary_key=True)
    subject_type: Mapped[str] = mapped_column(String(50))
    trust_score: Mapped[float] = mapped_column(Float, default=0.5)
    last_seen: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    total_requests: Mapped[int] = mapped_column(default=0)
    denied_requests: Mapped[int] = mapped_column(default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class DatabaseManager:
    """
    Manages PostgreSQL database connections and operations.
    Implements connection retry logic and pooling optimization.
    """
    
    def __init__(self, settings: Settings):
        self.settings = settings
        self._engine = None
        self._session_factory = None
        self.max_retries = int(os.getenv('CONNECTION_RETRY_ATTEMPTS', '5'))
        self.retry_delay = int(os.getenv('CONNECTION_RETRY_DELAY', '5'))
    
    async def initialize(self):
        """Initialize database connection with retry logic."""
        for attempt in range(self.max_retries):
            try:
                logger.info(f"Database connection attempt {attempt + 1}/{self.max_retries}",
                           host=self.settings.POSTGRES_HOST,
                           port=self.settings.POSTGRES_PORT)
                
                # Create async engine with optimized pooling
                self._engine = create_async_engine(
                    self.settings.database_url,
                    echo=False,
                    pool_size=int(os.getenv('DATABASE_POOL_SIZE', '5')),
                    max_overflow=int(os.getenv('DATABASE_MAX_OVERFLOW', '10')),
                    pool_recycle=int(os.getenv('DATABASE_POOL_RECYCLE', '3600')),
                    connect_args={
                        'timeout': 30,
                    }
                )
                
                self._session_factory = async_sessionmaker(
                    self._engine,
                    class_=AsyncSession,
                    expire_on_commit=False
                )
                
                # Test connection
                async with self._engine.begin() as conn:
                    await conn.run_sync(Base.metadata.create_all)
                
                logger.info("Database connection established and tables created",
                           host=self.settings.POSTGRES_HOST)
                return
                
            except Exception as e:
                logger.warning(f"Database connection failed: {e}",
                              attempt=attempt + 1,
                              max_retries=self.max_retries)
                
                if attempt < self.max_retries - 1:
                    logger.info(f"Retrying in {self.retry_delay}s...")
                    await asyncio.sleep(self.retry_delay)
                else:
                    logger.error("Failed to initialize database after all retries",
                                host=self.settings.POSTGRES_HOST)
                    raise RuntimeError(
                        f"Failed to connect to database at {self.settings.POSTGRES_HOST}:{self.settings.POSTGRES_PORT} "
                        f"after {self.max_retries} attempts"
                    ) from e
    
    async def close(self):
        """Close database connection."""
        if self._engine:
            await self._engine.dispose()
            logger.info("Database connection closed")
    
    async def store_artifact(self, artifact) -> bool:
        """Store artifact metadata in database."""
        import json
        
        async with self._session_factory() as session:
            try:
                record = ArtifactRecord(
                    artifact_id=artifact.artifact_id,
                    artifact_type=artifact.artifact_type,
                    content_hash=artifact.content_hash,
                    creator_subject_id=artifact.creator_subject_id,
                    created_at=artifact.created_at,
                    edge_node_origin=artifact.edge_node_origin,
                    trust_score_at_creation=artifact.trust_score_at_creation,
                    signature=artifact.signature,
                    parent_artifact_id=artifact.parent_artifact_id if hasattr(artifact, 'parent_artifact_id') else None,
                    metadata_json=json.dumps(artifact.metadata) if artifact.metadata else None
                )
                session.add(record)
                await session.commit()
                logger.info("Artifact stored", artifact_id=artifact.artifact_id)
                return True
            except Exception as e:
                await session.rollback()
                logger.error("Failed to store artifact", error=str(e))
                return False
    
    async def get_artifact(self, artifact_id: str):
        """Retrieve artifact by ID."""
        from models import Artifact
        import json
        
        async with self._session_factory() as session:
            result = await session.execute(
                select(ArtifactRecord).where(ArtifactRecord.artifact_id == artifact_id)
            )
            record = result.scalar_one_or_none()
            
            if not record:
                return None
            
            return Artifact(
                artifact_id=record.artifact_id,
                artifact_type=record.artifact_type,
                content_hash=record.content_hash,
                creator_subject_id=record.creator_subject_id,
                created_at=record.created_at,
                edge_node_origin=record.edge_node_origin,
                trust_score_at_creation=record.trust_score_at_creation,
                signature=record.signature,
                parent_artifact_id=record.parent_artifact_id,
                metadata=json.loads(record.metadata_json) if record.metadata_json else {}
            )
    
    async def get_artifacts_by_type(
        self,
        artifact_type: str,
        limit: int = 100
    ) -> List:
        """Get artifacts by type."""
        async with self._session_factory() as session:
            result = await session.execute(
                select(ArtifactRecord)
                .where(ArtifactRecord.artifact_type == artifact_type)
                .order_by(ArtifactRecord.created_at.desc())
                .limit(limit)
            )
            return result.scalars().all()
    
    async def update_subject_stats(
        self,
        subject_id: str,
        subject_type: str,
        request_allowed: bool
    ):
        """Update subject statistics for trust scoring."""
        async with self._session_factory() as session:
            result = await session.execute(
                select(SubjectRecord).where(SubjectRecord.subject_id == subject_id)
            )
            record = result.scalar_one_or_none()
            
            if record:
                record.last_seen = datetime.now(timezone.utc)
                record.total_requests += 1
                if not request_allowed:
                    record.denied_requests += 1
            else:
                record = SubjectRecord(
                    subject_id=subject_id,
                    subject_type=subject_type,
                    trust_score=0.5,
                    last_seen=datetime.now(timezone.utc),
                    total_requests=1,
                    denied_requests=0 if request_allowed else 1
                )
                session.add(record)
            
            await session.commit()
