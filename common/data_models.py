# In a real application, this might use SQLAlchemy or another ORM.
# For the MVP, we'll use simple dictionaries or dataclasses.

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Any, Optional

@dataclass
class Job:
    id: str
    dataset_id: str
    type: str
    params: Dict[str, Any]
    status: str = "pending"
    created_at: datetime = field(default_factory=datetime.utcnow)
    finished_at: Optional[datetime] = None
    result_refs: Dict[str, str] = field(default_factory=dict)

@dataclass
class Dataset:
    id: str
    name: str
    type: str  # 'raster' or 'vector'
    crs: str
    owner: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    # Add other relevant fields from the spec
