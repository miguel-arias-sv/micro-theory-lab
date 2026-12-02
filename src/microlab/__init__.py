"""microlab: the formulas behind micro-theory-lab.

Closed-form solutions for the standard models of graduate microeconomic theory
(Jehle & Reny, *Advanced Microeconomic Theory*, 3rd ed.), with the theorems as numerical checks.
"""

from .consumer import (
    CES,
    FAMILIES,
    CobbDouglas,
    Leontief,
    PerfectSubstitutes,
    Preferences,
    QuasiLinear,
    make_preferences,
    revealed_preference_check,
    slutsky_decomposition,
)
from .equilibrium import CobbDouglasExchange, CompetitiveIndustry, ExchangeEconomy
from .producer import CobbDouglasTech
from .uncertainty import CARA, CRRA, lottery_summary

__version__ = "0.1.0"

__all__ = [
    "CES",
    "CARA",
    "CRRA",
    "FAMILIES",
    "CobbDouglas",
    "CobbDouglasExchange",
    "CobbDouglasTech",
    "CompetitiveIndustry",
    "ExchangeEconomy",
    "Leontief",
    "PerfectSubstitutes",
    "Preferences",
    "QuasiLinear",
    "lottery_summary",
    "make_preferences",
    "revealed_preference_check",
    "slutsky_decomposition",
]
