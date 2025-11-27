import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Batch(Base):
    """Batch table for tracking bulk processing operations."""

    __tablename__ = "batches"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    status = Column(String, nullable=False, default="processing")
    started_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    total_rows = Column(Integer, nullable=False, default=0)

    # Relationship to hospital rows
    hospital_rows = relationship(
        "HospitalRow", back_populates="batch", cascade="all, delete-orphan"
    )

    def __repr__(self):
        return (
            f"<Batch(id={self.id}, status={self.status}, total_rows={self.total_rows})>"
        )


class HospitalRow(Base):
    """HospitalRow table for individual hospital records in a batch."""

    __tablename__ = "hospital_rows"

    id = Column(Integer, primary_key=True, autoincrement=True)
    batch_id = Column(UUID(as_uuid=True), ForeignKey("batches.id"), nullable=False)
    row_index = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    status = Column(String, nullable=False, default="pending")
    external_id = Column(Integer, nullable=True)
    error_message = Column(String, nullable=True)

    # Relationship to batch
    batch = relationship("Batch", back_populates="hospital_rows")

    def __repr__(self):
        return f"<HospitalRow(id={self.id}, batch_id={self.batch_id}, name={self.name}, status={self.status})>"
