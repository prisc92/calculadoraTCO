from collections.abc import Sequence


def net_present_value(costs: Sequence[float], discount_rate: float) -> float:
    return sum(
        cost / (1 + discount_rate) ** year
        for year, cost in enumerate(costs, start=1)
    )


def first_break_even_year(cumulative_savings: Sequence[float]) -> int | None:
    return next(
        (
            year
            for year, savings in enumerate(cumulative_savings, start=1)
            if savings >= 0
        ),
        None,
    )


def roi(net_savings: float, initial_investment: float) -> float | None:
    """
    ROI clásico: cuánto ahorro neto se generó por cada dólar invertido
    en la migración, expresado en porcentaje.

    net_savings ya viene neto de la inversión de migración (porque
    migration_one_time y training_one_time se suman dentro de "cloud"
    en el año 1, y net_savings = total_on_prem - total_cloud). Por eso
    aquí NO se resta initial_investment de nuevo en el numerador; hacerlo
    descontaría la inversión dos veces.
    """
    if initial_investment == 0:
        return None

    return net_savings / initial_investment * 100


def sustainable_break_even_year(
    cumulative_savings: Sequence[float],
) -> int | None:
    for index, savings in enumerate(cumulative_savings):
        if savings >= 0 and all(
            value >= 0 for value in cumulative_savings[index:]
        ):
            return index + 1

    return None