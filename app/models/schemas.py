from pydantic import BaseModel
from typing import List


class Clause(BaseModel):

    clause_name: str

    clause_text: str

    risk_level: str

    explanation: str


class ContractAnalysis(BaseModel):

    contract_type: str

    overall_risk_score: int

    clauses: List[Clause]

    recommendations: List[str]