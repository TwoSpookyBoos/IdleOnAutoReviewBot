from consts.consts_autoreview import EmojiType
from consts.consts_item_data import ITEM_DATA

from models.advice.advice import Advice

from utils.number_formatting import round_and_trim
from utils.safer_data_handling import safer_math_log
from utils.text_formatting import getItemCodeName

from utils.logging import get_logger

logger = get_logger(__name__)


class GoldenFood:
    """
    A stack of a golden food: its bonus at a given Golden Food multi, and advice
    """

    def __init__(self, name: str, amount: int = 0, max_amount: int | None = None):
        self.name = name
        self.amount = amount
        item_data = ITEM_DATA[getItemCodeName(name)]
        self.bonus_coefficient = item_data.amount
        self._description = item_data.description
        self._max_amount = max_amount

    def get_bonus(self, golden_food_multi: float) -> float:
        return self._bonus_at(golden_food_multi, self.amount)

    def _bonus_at(self, golden_food_multi: float, amount: int) -> float:
        # _customBlock_GoldFoodBonuses in source. Last update v2.48 Jan 01 2026
        log_value = safer_math_log(1 + amount, "lava")
        return (
            self.bonus_coefficient
            * 0.05
            * golden_food_multi
            * log_value
            * (1 + log_value / 2.14)
        )

    def get_bonus_advice(
        self,
        golden_food_multi: float,
        link_to_section: bool = True,
        worn: bool = False,
    ) -> Advice:
        """Advice for golden food bonus"""
        label = ""
        if worn:
            label += "Golden Food (worn) - "
        elif link_to_section:
            label += "{{Beanstalk|#beanstalk}} - "
        bonus_value = self.get_bonus(golden_food_multi)
        if self._max_amount is not None:
            goal = self._bonus_at(golden_food_multi, self._max_amount)
            bonus = f"{round_and_trim(bonus_value)}/{round_and_trim(goal)}"
        else:
            bonus = f"{round_and_trim(bonus_value)}"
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
