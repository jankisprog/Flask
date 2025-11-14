from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import Optional, Any, List, Iterable
import json
from pathlib import Path


@dataclass
class ListEntity:
    id: int
    name: str
    templateName: Optional[str]
    folderName: str
    totalContacts: int
    languages: Optional[Any] = None  # kept generic because source JSON shows null only
    lastDistributedOn: Optional[str] = ""  # empty string in JSON when not set
    lastModifiedOn: str = ""
    lastModifiedBy: Optional[str] = None
    hasViewPermission: bool = False
    isEmailDistribution: Optional[bool] = None
    customerId: int = field(default=0)

    @staticmethod
    def _coerce_total_contacts(value: Any) -> int:
        try:
            return int(value) if value not in (None, "") else 0
        except (ValueError, TypeError):
            return 0

    @classmethod
    def from_dict(cls, data: dict) -> "ListEntity":
        return cls(
            id=int(data.get("id")),
            name=data.get("name", ""),
            templateName=data.get("templateName"),
            folderName=data.get("folderName", ""),
            totalContacts=cls._coerce_total_contacts(data.get("totalContacts")),
            languages=data.get("languages"),
            lastDistributedOn=data.get("lastDistributedOn") or "",
            lastModifiedOn=data.get("lastModifiedOn", ""),
            lastModifiedBy=data.get("lastModifiedBy"),
            hasViewPermission=bool(data.get("hasViewPermission", False)),
            isEmailDistribution=data.get("isEmailDistribution"),
            customerId=int(data.get("customerId", 0)),
        )

    def to_dict(self) -> dict:
        d = asdict(self)
        # Keep totalContacts as string if you want to mirror original file format
        d["totalContacts"] = str(self.totalContacts)
        return d


def load_list_entities(json_path: str | Path) -> List[ListEntity]:
    path = Path(json_path)
    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)
    return [ListEntity.from_dict(item) for item in raw]


def save_list_entities(entities: Iterable[ListEntity], json_path: str | Path) -> None:
    path = Path(json_path)
    serializable = [e.to_dict() for e in entities]
    with path.open("w", encoding="utf-8") as f:
        json.dump(serializable, f, ensure_ascii=False, indent=4)


__all__ = ["ListEntity", "load_list_entities", "save_list_entities"]
