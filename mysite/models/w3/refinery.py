from functools import cached_property
from math import ceil, floor

from consts.consts_autoreview import ValueToMulti
from consts.consts_w3 import (
    refinery_combustion_cycles_per_synthesis_cycle,
    refinery_dict,
    refinery_max_powerpercycle,
    refinery_max_rank_no_panda,
    refinery_max_rank_panda,
    refinery_polymerization_base_cycles_per_synthesis_cycle,
)
from models.advice.advice import Advice
from models.general.session_data import session_data
from utils.number_formatting import parse_number
from utils.safer_data_handling import safe_loads, safer_index, safer_math_pow


class Salt:
    def __init__(
        self,
        refinery: "Refinery",
        name: str,
        info: list,
        raw_salt: list,
        unlocked_count: int,
    ):
        self.refinery = refinery
        self.name: str = name
        self.rank: int = parse_number(safer_index(raw_salt, 1, 0), 0)
        self.running: bool = bool(parse_number(safer_index(raw_salt, 3, 0), 0))
        self.auto_refine: int = parse_number(safer_index(raw_salt, 4, 0), 0)
        save_index, self.image, self.tab, self.previous_salt_consumption = info
        # "Refinery"[3 + index] in source
        self.index: int = save_index - 3
        self.unlocked: bool = unlocked_count > self.index
        # Linked by Refinery once every salt is parsed
        self.previous_salt: Salt | None = None
        self.next_salt: Salt | None = None

    @cached_property
    def cycles_per_synthesis_cycle(self) -> float:
        match self.tab:
            case 0:
                return refinery_combustion_cycles_per_synthesis_cycle
            case 1:
                return 1
            case _:
                return self.refinery.polymerization_cycles_per_synthesis_cycle

    @cached_property
    def consumption_scaling(self) -> float:
        # "CostsMulti" in source: how much of the previous salt this one consumes.
        # Each merit level lowers it for one more salt, starting from Orange
        # Depends on: merits[2][6]
        merit_level = session_data.account.merits[2][6].level
        return 1.3 if merit_level >= self.index else 1.5

    @cached_property
    def output_per_cycle(self) -> int:
        # "PowerPerCycle" in source
        # Depends on: companions['Panda']
        panda_bonus = session_data.account.companions["Panda"].bonus
        return int(
            floor(
                min(
                    refinery_max_powerpercycle,
                    safer_math_pow(self.rank, 1.3) * (1 + panda_bonus),
                )
            )
        )

    @property
    def output_maxed(self) -> bool:
        return self.output_per_cycle >= refinery_max_powerpercycle

    @property
    def output(self) -> float:
        return self.output_per_cycle * self.cycles_per_synthesis_cycle

    @cached_property
    def consumed(self) -> float:
        next_salt = self.next_salt
        if next_salt is None or not next_salt.unlocked or next_salt.rank == 0:
            return 0
        return (
            floor(safer_math_pow(next_salt.rank, next_salt.consumption_scaling))
            * next_salt.previous_salt_consumption
            * next_salt.cycles_per_synthesis_cycle
        )

    @property
    def excess(self) -> bool:
        return self.output >= self.consumed

    @property
    def excess_or_deficit(self) -> str:
        return "excess" if self.excess else "deficit"

    @property
    def excess_amount(self) -> float:
        """Per Synthesis cycle"""
        return self.output - self.consumed

    @cached_property
    def max_rank_with_excess(self) -> int:
        previous_salt = self.previous_salt
        next_salt = self.next_salt
        next_salt_ranked = (
            next_salt is None or not next_salt.unlocked or next_salt.rank != 0
        )
        if (
            previous_salt is None
            or not previous_salt.excess
            or self.output_maxed
            or not next_salt_ranked
        ):
            return self.rank
        # Highest rank the previous salt's output can feed
        supported_rank = max(
            0,
            ceil(
                safer_math_pow(
                    previous_salt.output
                    / (
                        self.previous_salt_consumption * self.cycles_per_synthesis_cycle
                    ),
                    1 / self.consumption_scaling,
                )
                - 1
            ),
        )
        return max(self.rank, supported_rank)

    def get_advice(self) -> Advice:
        match self.name:
            case "Red" | "Green":
                # Nothing feeds them, so rank up until Power Per Cycle maxes out
                if self.output_maxed:
                    goal = self.rank
                elif session_data.account.companions.has("Panda"):
                    goal = refinery_max_rank_panda
                else:
                    goal = refinery_max_rank_no_panda
            case _:
                goal = self.max_rank_with_excess
        return Advice(
            label=f"{self.name} Salt",
            picture_class=self.image,
            progression=self.rank,
            goal=goal,
        )

    def get_excess_advice(self) -> Advice:
        output_maxed_note = (
            f"<br>Power Per Cycle max of {int(refinery_max_powerpercycle):,} "
            f"has been reached! Ranking up won't create any more Salts per cycle."
            if self.output_maxed
            else ""
        )
        # Polymerization salts are shown per their own, much longer, cycle
        excess_amount = (
            self.excess_amount / self.cycles_per_synthesis_cycle
            if self.tab == 2
            else self.excess_amount
        )
        return Advice(
            label=f"Rank {self.rank} {self.name} Salt: {self.excess_or_deficit}"
            f"{output_maxed_note}",
            picture_class=self.image,
            goal=f"{excess_amount:,.0f}",
        )


class Refinery(dict[str, Salt]):
    def __init__(self, raw_data: dict):
        super().__init__()
        raw_refinery = safe_loads(raw_data.get("Refinery", []))
        # "Refinery"[0][0] in source: how many salts are unlocked
        unlocked_count = int(
            parse_number(safer_index(safer_index(raw_refinery, 0, []), 0, 0), 0)
        )
        previous_salt: Salt | None = None
        for name, info in refinery_dict.items():
            salt = Salt(
                self,
                name,
                info,
                safer_index(raw_refinery, info[0], []),
                unlocked_count,
            )
            if previous_salt is not None:
                salt.previous_salt = previous_salt
                previous_salt.next_salt = salt
            self[name] = salt
            previous_salt = salt

    @cached_property
    def polymerization_cycles_per_synthesis_cycle(self) -> float:
        # "CycleInitialTime" in source: tab 2 has its own extra speed on top of the
        # bonuses shared by all tabs. Ignores the rounding up of each cycle time
        # Depends on: meals['Tasty Treat'], research.grid['Materials Science']
        account = session_data.account
        polymerization_speed = (
            account.meals["Tasty Treat"].value
            + account.research.grid["Materials Science"].value
        )
        return refinery_polymerization_base_cycles_per_synthesis_cycle * ValueToMulti(
            polymerization_speed
        )
