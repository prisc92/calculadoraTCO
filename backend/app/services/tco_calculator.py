import pandas as pd

from app.domain.metrics import (
    net_present_value,
    roi,
    sustainable_break_even_year,
)
from app.domain.scenarios import SCENARIO_ADJUSTMENTS
from app.schemas.analysis import AnalysisRequest, AnalysisResult, YearResult


def calculate_tco(request: AnalysisRequest) -> AnalysisResult:
    adjustment = SCENARIO_ADJUSTMENTS[request.scenario]

    growth = (
        request.annual_growth_rate / 100
    ) * adjustment.growth_multiplier

    inflation = request.annual_inflation_rate / 100
    discount = request.discount_rate / 100

    on_prem_opex = (
        request.on_prem.licenses_annual
        + request.on_prem.facilities_annual
        + request.on_prem.staff_annual
        + request.on_prem.continuity_annual
        + request.on_prem.downtime_annual
    )

    cloud_opex = (
        (request.cloud.compute_monthly + request.cloud.storage_monthly) * 12
        + request.cloud.network_annual
        + request.cloud.support_annual
        + request.cloud.staff_annual
        + request.cloud.security_annual
        + request.cloud.lock_in_risk_annual
    ) * adjustment.cloud_cost_multiplier

    records: list[dict[str, float | int]] = []

    for year in range(1, request.years + 1):
        annual_factor = (
            (1 + growth) ** (year - 1)
            * (1 + inflation) ** (year - 1)
        )

        on_prem = on_prem_opex * annual_factor
        cloud = cloud_opex * annual_factor

        if year == 1:
            on_prem += request.on_prem.hardware_capex
            cloud += (
                request.cloud.migration_one_time
                + request.cloud.training_one_time
            )

        if year == request.on_prem.refresh_year:
            on_prem += request.on_prem.refresh_capex

        records.append(
            {
                "year": year,
                "on_prem": on_prem,
                "cloud": cloud,
            }
        )

    projection = pd.DataFrame(records)

    projection["annual_savings"] = (
        projection["on_prem"] - projection["cloud"]
    )

    projection["cumulative_savings"] = (
        projection["annual_savings"].cumsum()
    )

    projection["present_value_on_prem"] = (
        projection["on_prem"] / (1 + discount) ** projection["year"]
    )

    projection["present_value_cloud"] = (
        projection["cloud"] / (1 + discount) ** projection["year"]
    )

    total_on_prem = float(projection["on_prem"].sum())
    total_cloud = float(projection["cloud"].sum())
    net_savings = total_on_prem - total_cloud

    migration_investment = (
        request.cloud.migration_one_time
        + request.cloud.training_one_time
    )

    recommendation = (
        "Cloud es la alternativa de menor TCO para el escenario seleccionado."
        if net_savings > 0
        else "On-Premises es la alternativa de menor TCO para el escenario seleccionado."
    )

    return AnalysisResult(
        service_name=request.service_name,
        currency=request.currency,
        scenario=request.scenario,
        years=[
            YearResult(**row)
            for row in projection.to_dict(orient="records")
        ],
        total_on_prem=total_on_prem,
        total_cloud=total_cloud,
        npv_on_prem=net_present_value(
            projection["on_prem"].tolist(),
            discount,
        ),
        npv_cloud=net_present_value(
            projection["cloud"].tolist(),
            discount,
        ),
        net_savings=net_savings,
        roi_percent=roi(net_savings, migration_investment),
        break_even_year=sustainable_break_even_year(
            projection["cumulative_savings"].tolist()
        ),
        cost_per_service_on_prem=(
            total_on_prem / request.services_supported
        ),
        cost_per_service_cloud=(
            total_cloud / request.services_supported
        ),
        recommendation=recommendation,
    )