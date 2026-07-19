from dataclasses import dataclass


@dataclass(frozen=True)
class CostCatalogItem:
    code: str
    name: str
    alternative: str
    financial_type: str
    frequency: str
    hidden: bool = False


COST_CATALOG = (
    CostCatalogItem(
        "ONPREM_HARDWARE",
        "Hardware inicial",
        "on_prem",
        "CAPEX",
        "unique",
    ),
    CostCatalogItem(
        "ONPREM_LICENSES",
        "Licencias",
        "on_prem",
        "OPEX",
        "annual",
    ),
    CostCatalogItem(
        "ONPREM_FACILITIES",
        "Energía e instalaciones",
        "on_prem",
        "OPEX",
        "annual",
    ),
    CostCatalogItem(
        "ONPREM_DOWNTIME",
        "Indisponibilidad",
        "on_prem",
        "OPEX",
        "annual",
        True,
    ),
    CostCatalogItem(
        "CLOUD_MIGRATION",
        "Migración",
        "cloud",
        "OPEX",
        "unique",
    ),
    CostCatalogItem(
        "CLOUD_COMPUTE",
        "Cómputo",
        "cloud",
        "OPEX",
        "monthly",
    ),
    CostCatalogItem(
        "CLOUD_EGRESS",
        "Salida de datos",
        "cloud",
        "OPEX",
        "annual",
        True,
    ),
    CostCatalogItem(
        "CLOUD_LOCK_IN",
        "Riesgo de lock-in",
        "cloud",
        "OPEX",
        "annual",
        True,
    ),
)