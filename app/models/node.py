from dataclasses import dataclass, field

@dataclass
class Node:
    id: int
    heading: str
    level: int
    body: str = ""

    parent = None
    children: list["Node"] = field(default_factory=list)