from functools import cached_property

from consts.consts_autoreview import EmojiType
from consts.consts_item_data import ITEM_DATA, raw_item_data

from models.advice.advice import Advice

from utils.number_formatting import round_and_trim
from utils.safer_data_handling import safer_math_log
from utils.text_formatting import getItemCodeName

from utils.logging import get_logger

logger = get_logger(__name__)


class GoldenFood:
    """
    Class for track of golden item, calculate it's bonus and generate advice
    for it
    """

    def __init__(
        self,
        name: str,
        amount: int = 0,
        golden_food_multi: float = 1,
        max_amount: int | None = None,
    ):
        self.name = name
        self.amount = amount
        item_data = ITEM_DATA[getItemCodeName(name)]
        self.bonus_coefficient = item_data.amount
        self._description = item_data.description
        self._golden_food_multi = golden_food_multi
        self._max_amount = max_amount

    @property
    def golden_food_multi(self) -> float:
        return self._golden_food_multi

    @cached_property
    def bonus_value(self) -> float:
        return self._calculate_bonus(self.amount)

    @cached_property
    def max_bonus(self) -> float | None:
        if self._max_amount is None:
            return None
        return self._calculate_bonus(self._max_amount)

    def _calculate_bonus(self, amount):
        # _customBlock_GoldFoodBonuses in source. Last update v2.48 Jan 01 2026
        log_value = safer_math_log(1 + amount, "lava")
        return (
            self.bonus_coefficient
            * 0.05
            * self.golden_food_multi
            * log_value
            * (1 + log_value / 2.14)
        )

    def get_bonus_advice(
        self, link_to_section: bool = True, worn: bool = False
    ) -> Advice:
        """Advice for golden food bonus"""
        label = ""
        if worn:
            label += "Golden Food (worn) - "
        elif link_to_section:
            label += "{{Beanstalk|#beanstalk}} - "
        if self.max_bonus is not None:
            goal = self.max_bonus
            bonus = f"{round_and_trim(self.bonus_value)}/{round_and_trim(goal)}"
        else:
            bonus = f"{round_and_trim(self.bonus_value)}"
            goal = EmojiType.INFINITY.value
        description = (
            self._description.replace(". Golden foods are never consumed", "")
            .replace("[", bonus)
            .strip()
        )
        label += f"{self.name}:<br>{description}"
        return Advice(
            label=label, picture_class=self.name, progression=self.amount, goal=goal
        )


def get_worn_golden_food(
    character, effect: str, golden_food_multi: float
) -> GoldenFood | None:
    # Last matching slot wins
    worn = None
    for food in character.equipment.foods:
        item = raw_item_data.get(food.codename, {})
        if item.get("Type") == "GOLDEN_FOOD" and item.get("Effect") == effect:
            worn = GoldenFood(
                item["Name"].replace("_", " "), food.amount, golden_food_multi
            )
    return worn


class GoldenFoodMulti:
    # "GfoodBonusMULTI" in source, per character. Last updated in v2.531.0

    def __init__(self, outer: float, family: float, sources: dict[str, float]):
        self.outer = outer
        self.family = family
        self.sources = sources

    @cached_property
    def total(self) -> float:
        return self.outer * (self.family + sum(self.sources.values()) / 100)
