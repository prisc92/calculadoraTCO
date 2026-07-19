from dataclasses import dataclass

from app.schemas.analysis import ScenarioName


@dataclass(frozen=True)
class ScenarioAdjustment:
    growth_multiplier: float
    cloud_cost_multiplier: float


SCENARIO_ADJUSTMENTS = {
    ScenarioName.CONSERVATIVE: ScenarioAdjustment(1.25, 1.15),
    ScenarioName.BASE: ScenarioAdjustment(1.00, 1.00),
    ScenarioName.OPTIMISTIC: ScenarioAdjustment(0.80, 0.85),
}