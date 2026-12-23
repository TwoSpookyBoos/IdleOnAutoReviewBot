from functools import cached_property

from consts.consts_item_data import raw_item_data
from consts.general.golden_food import golden_food_data
from consts.w6.beanstalk import (
    golden_food_max_tier,
    golden_food_tier_require,
    golden_food_order,
)

from models.advice.advice import Advice
from models.general.golden_food import GoldenFood
from models.general.session_data import session_data

from utils.number_formatting import parse_number
from utils.safer_data_handling import safe_loads, safer_index
from utils.text_formatting import getItemCodeName, notateNumber

from utils.logging import get_logger

logger = get_logger(__name__)


class BeanstalkDeposit(GoldenFood):

    def __init__(self, golden_food_name: str, tier: int):
        self.tier = min(tier, golden_food_max_tier)
        amount = golden_food_tier_require[self.tier]
        max_amount = None
        if self.tier < golden_food_max_tier:
            max_amount = golden_food_tier_require[golden_food_max_tier]
        super().__init__(golden_food_name, amount, max_amount)

    def next_tier_progress_advice(self, amount: int) -> Advice | None:
        next_tier = self.tier + 1
        if next_tier > golden_food_max_tier:
            logger.error(f"Can't create advice for max tier Golden Food: {self.name}")
            return None

        next_tier_require = golden_food_tier_require[next_tier]
        if amount >= next_tier_require:
            progress = notateNumber("Basic", next_tier_require, 0)
            goal = "Deposit"
        else:
            goal = notateNumber("Match", next_tier_require, 0, "K")
            progress = notateNumber("Match", amount, matchString=goal)
        golden_food_info = golden_food_data.get(self.name, {})
        resource = golden_food_info.get("Resource Image", "placeholder")
        source = golden_food_info.get("Source", "Unknown")
        return Advice(
            label=f"{self.name}: {source}",
            picture_class=self.name,
            progression=progress,
            goal=goal,
            resource=resource,
        )

    def get_bonus_advice(
        self,
        golden_food_multi: float,
        link_to_section: bool = True,
        worn: bool = False,
    ) -> Advice:
        advice = super().get_bonus_advice(golden_food_multi, link_to_section, worn)
        advice.change_progress(self.tier, golden_food_max_tier)
        return advice

    def alert_advice(self, have_amount: int) -> Advice | None:
        next_tier = self.tier + 1
        if next_tier > golden_food_max_tier:
            return None
        next_tier_require = golden_food_tier_require[next_tier]
        if have_amount < next_tier_require:
            return None
        return Advice(
            label=f"{{{{Beanstalk|#beanstalk}}}} - {self.name} is ready to deposit!",
            picture_class="beanstalk",
            resource=self.name,
        )


class Beanstalk(dict[str, BeanstalkDeposit]):
    """
    Class for Beanstalk and Golden Food that deposited to it.
    Use Beanstalk[golden_food_name] to get deposited info.
    """

    def __init__(self, raw_data: dict):
        raw_ninja_list = safe_loads(raw_data.get("Ninja", []))
        raw_beanstalk_list = safer_index(raw_ninja_list, 104, [])
        if not raw_beanstalk_list:
            logger.warning("Beanstalk data not present")
            raw_beanstalk_list = [0] * len(golden_food_order)
        for index, golden_food_name in enumerate(golden_food_order):
            tier = raw_beanstalk_list[index]
            self[golden_food_name] = BeanstalkDeposit(golden_food_name, tier)
        raw_optlacc = raw_data.get("OptLacc", [])
        self._quest_tier = int(parse_number(safer_index(raw_optlacc, 475, 0), 0) >= 1)

    @cached_property
    def unlocked_tier(self) -> int:
        # Depends on: sneaking.emporium
        emporium = session_data.account.sneaking.emporium
        tier_1 = emporium["Gold Food Beanstalk"].obtained
        tier_2 = emporium["Supersized Gold Beanstacking"].obtained
        return self._quest_tier + int(tier_1) + int(tier_2)

    @cached_property
    def golden_food_multi(self) -> float:
        # Depends on: characters[].golden_food_multi
        # The multi is per character, the section shows the best
        return max(
            (
                character.golden_food_multi
                for character in session_data.account.characters
            ),
            default=1,
        )

    def get_deposit_for_effect(self, effect: str) -> BeanstalkDeposit | None:
        # Depends on: sneaking.emporium['Gold Food Beanstalk']
        # Only the first deposit counts
        emporium = session_data.account.sneaking.emporium
        if not emporium["Gold Food Beanstalk"].obtained:
            return None
        for deposit in self.values():
            item = raw_item_data.get(getItemCodeName(deposit.name), {})
            if item.get("Effect") == effect:
                return deposit if deposit.tier > 0 else None
        return None
