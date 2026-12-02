from dataclasses import dataclass


@dataclass
class Quarter:
    division: int
    quarter: str
    oee_pct: float
    scrap_rate_pct: float
    absenteeism_rate_pct: float
    employee_turnover_ann_pct: float


