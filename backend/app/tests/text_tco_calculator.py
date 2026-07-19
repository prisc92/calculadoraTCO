from app.schemas.analysis import (
    AnalysisRequest,
    CloudCosts,
    OnPremCosts,
    ScenarioName,
)
from app.services.tco_calculator import calculate_tco


def test_calculate_tco_returns_projection_and_metrics():
    request = AnalysisRequest(
        service_name="ERP",
        years=5,
        scenario=ScenarioName.BASE,
        annual_growth_rate=8,
        annual_inflation_rate=3,
        discount_rate=10,
        services_supported=2,
        on_prem=OnPremCosts(
            hardware_capex=50000,
            refresh_capex=40000,
            licenses_annual=12000,
            facilities_annual=6000,
            staff_annual=30000,
            continuity_annual=5000,
            downtime_annual=4000,
        ),
        cloud=CloudCosts(
            migration_one_time=20000,
            compute_monthly=2800,
            storage_monthly=700,
            network_annual=3000,
            support_annual=6000,
            staff_annual=12000,
            security_annual=4000,
            training_one_time=3000,
        ),
    )

    result = calculate_tco(request)

    assert len(result.years) == 5
    assert result.total_on_prem > 0
    assert result.total_cloud > 0
    assert result.cost_per_service_on_prem == result.total_on_prem / 2