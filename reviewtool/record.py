from dataclasses import dataclass, field


@dataclass
class Record:
    id: str
    title: str
    authors: list = field(default_factory=list)
    year: int = None
    doi: str = ""
    source: str = ""