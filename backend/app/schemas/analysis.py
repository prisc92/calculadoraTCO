from enum import Enum

from pydantic import BaseModel, Field


class Currency(str, Enum):
    USD = "USD"
    EUR = "EUR"


class ScenarioName(str, Enum):
    CONSERVATIVE = "conservative"
    BASE = "base"
    OPTIMISTIC = "optimistic"


class OnPremCosts(BaseModel):
    hardware_capex: float = Field(0, ge=0)
    refresh_capex: float = Field(0, ge=0)
    refresh_year: int = Field(4, ge=2, le=10)
    licenses_annual: float = Field(0, ge=0)
    facilities_annual: float = Field(0, ge=0)
    staff_annual: float = Field(0, ge=0)
    continuity_annual: float = Field(0, ge=0)
    downtime_annual: float = Field(0, ge=0)


class CloudCosts(BaseModel):
    migration_one_time: float = Field(0, ge=0)
    compute_monthly: float = Field(0, ge=0)
    storage_monthly: float = Field(0, ge=0)
    network_annual: float = Field(0, ge=0)
    support_annual: float = Field(0, ge=0)
    staff_annual: float = Field(0, ge=0)
    security_annual: float = Field(0, ge=0)
    training_one_time: float = Field(0, ge=0)
    lock_in_risk_annual: float = Field(0, ge=0)


class AnalysisRequest(BaseModel):
    service_name: str = Field(..., min_length=2, max_length=100)
    currency: Currency = Currency.USD
    scenario: ScenarioName = ScenarioName.BASE
    years: int = Field(5, ge=3, le=5)
    annual_growth_rate: float = Field(8, ge=0, le=100)
    annual_inflation_rate: float = Field(3, ge=0, le=100)
    discount_rate: float = Field(10, ge=0, le=100)
    services_supported: int = Field(1, ge=1)
    on_prem: OnPremCosts
    cloud: CloudCosts


class YearResult(BaseModel):
    year: int
    on_prem: float
    cloud: float
    annual_savings: float
    cumulative_savings: float
    present_value_on_prem: float
    present_value_cloud: float


class AnalysisResult(BaseModel):
    service_name: str
    currency: Currency
    scenario: ScenarioName
    years: list[YearResult]
    total_on_prem: float
    total_cloud: float
    npv_on_prem: float
    npv_cloud: float
    net_savings: float
    roi_percent: float | None
    break_even_year: int | None
    cost_per_service_on_prem: float
    cost_per_service_cloud: float
    recommendation: str