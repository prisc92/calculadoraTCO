from fastapi import APIRouter

from app.schemas.analysis import AnalysisRequest, AnalysisResult
from app.services.tco_calculator import calculate_tco

router = APIRouter(prefix="/analyses", tags=["Análisis TCO"])


@router.post("/calculate", response_model=AnalysisResult)
def calculate_analysis(request: AnalysisRequest) -> AnalysisResult:
    """Calcula la comparación financiera Cloud vs On-Premises."""
    return calculate_tco(request)