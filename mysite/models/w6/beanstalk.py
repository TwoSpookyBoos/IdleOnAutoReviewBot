from functools import cached_property

from consts.consts_autoreview import MultiToValue, ValueToMulti
from consts.consts_item_data import raw_item_data
from consts.consts_w1 import get_seraph_cosmos_multi
from consts.general.golden_food import golden_food_data
from consts.general.talents import (
    apocalypse_wow_talent_index,
    haungry_for_gold_talent_index,
)
from consts.idleon.lava_func import lava_func
from consts.w6.beanstalk import (
    golden_food_max_tier,
    golden_food_tier_require,
    golden_food_order,
)

from models.advice.advice import Advice
from models.general.golden_food import (
    GoldenFood,
    GoldenFoodMulti,
    get_worn_golden_food,
)
from models.general.session_data import session_data
from models.w1.star_signs import get_infinite_star_sign_levels

from utils.all_talentsDict import all_talentsDict

from utils.number_formatting import parse_number, round_and_trim
from utils.safer_data_handling import safe_loads, safer_index
from utils.text_formatting import getItemCodeName, notateNumber

from utils.logging import get_logger

logger = get_logger(__name__)


class BeanstalkDeposit(GoldenFood):

    def __init__(
        self,
        golden_food_name: str,
        tier: int,
        beanstalk: "Beanstalk",
        character_index: int | None = None,
    ):
        self.tier = min(tier, golden_food_max_tier)
        amount = golden_food_tier_require[self.tier]
        max_amount = None
        if self.tier < golden_food_max_tier:
            max_amount = golden_food_tier_require[golden_food_max_tier]
        super().__init__(golden_food_name, amount, max_amount=max_amount)
        self.beanstalk = beanstalk
        # None: account-wide deposit, valued at the best character's multi
        self._character_index = character_index

    @property
    def golden_food_multi(self) -> float:
        if self._character_index is None:
            return self.beanstalk.golden_food_multi
        return self.beanstalk.character_multis[self._character_index].total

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

    def get_bonus_advice(self, link_to_section: bool = True) -> Advice:
        advice = super().get_bonus_advice(link_to_section)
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
            self[golden_food_name] = BeanstalkDeposit(golden_food_name, tier, self)
        raw_optlacc = raw_data.get("OptLacc", [])
        self._quest_tier = int(parse_number(safer_index(raw_optlacc, 475, 0), 0) >= 1)
        self._character_foods: dict[
            tuple[int, str], tuple[GoldenFood | None, BeanstalkDeposit | None]
        ] = {}

    @cached_property
    def unlocked_tier(self) -> int:
        # Depends on: sneaking.emporium
        emporium = session_data.account.sneaking.emporium
        tier_1 = emporium["Gold Food Beanstalk"].obtained
        tier_2 = emporium["Supersized Gold Beanstacking"].obtained
        return self._quest_tier + int(tier_1) + int(tier_2)

    @cached_property
    def character_multis(self) -> dict[int, GoldenFoodMulti]:
        # "GfoodBonusMULTI" in source, per character. Last updated in v2.531.0
        # Depends on: armor_sets, companions, family_bonuses, death_note,
        # characters, star_signs, breeding, tesseract, cards, stamps,
        # achievements, alchemy_p2w.sigils, meals, bribes,
        # sneaking.pristine_charms, ballot, legend_talents, vault,
        # jelly_operator, alchemy_bubbles, get_best_talent_level
        account = session_data.account
        characters = account.characters
        companions = account.companions
        star_signs = account.star_signs
        achievements = account.achievements
        secret_set = MultiToValue(account.armor_sets["SECRET SET"].total_value)
        verminous_multi = companions.get_multi("Verminous", "Gold Food")
        outer = ValueToMulti(secret_set + MultiToValue(verminous_multi))
        family = max(1, account.family_bonuses["Shaman"].value)

        # Apocalypse Wow: best Death Bringer, times WOW maps
        apoc_talent = all_talentsDict[apocalypse_wow_talent_index]
        apoc_index = account.death_note.apocalypse_character_index
        wow_maps = (
            characters[apoc_index].apocalypses["WOW"].total
            if apoc_index is not None
            else 0
        )

        beanbie = star_signs["Beanbie Major"]
        infinite_levels = get_infinite_star_sign_levels(
            account.breeding.total_shiny_bonus_values["Infinite Star Signs"]
        )
        seraph_unlocked = star_signs["Seraph Cosmos"].unlocked
        cultism_level = account.tesseract.upgrades["Astrology Cultism"].level
        card_levels = {card.codename: card.level for card in account.cards}
        obstructions = account.jelly_operator.obstructions
        ballot_26 = account.ballot[26]
        # Per character ones filled below; order kept for the sum
        sources = {
            # EtcBonuses("8") not modelled
            "Haungry For Gold Talent": 0,
            "Golden Apple Stamp": account.stamps["Golden Apple Stamp"].total_value,
            "Nutty Crafter Achievement": 5 * achievements["Nutty Crafter"].complete,
            "Shimmeron Bubble": 0,
            "Emoji Veggie Sigil": account.alchemy_p2w.sigils["Emoji Veggie"].value,
            "Yumi Peachring Meal": account.meals["Yumi Peachring"].value,
            "Beanbie Major Star Sign": 0,
            "Gold from Lead Bribe": account.bribes["Gold from Lead"].bonus,
            "Gumm Stick Pristine Charm": (
                account.sneaking.pristine_charms["Gumm Stick"].value
            ),
            "Beanstacker Achievements": (
                2 * achievements["Beanstacker Trainee"].complete
                + 3 * achievements["Beanstacker Prodigy"].complete
            ),
            "Ballot": ballot_26.value * ballot_26.active,
            "Apocalypse Wow Talent": 0,
            "Purp Mushroom Companion": companions["Purp Mushroom"].bonus,
            "Midusian Appetite Legend Talent": (
                account.legend_talents["Midusian Appetite"].value
            ),
            "Bort The Cornhusk Card": min(
                4 * card_levels.get("cropfallEvent1", 0), 50
            ),
            "IdleOn 5th Anniversary Card": min(
                5 * card_levels.get("anni5Event1", 0), 50
            ),
            "Vanillie Companion": companions["Vanillie"].bonus,
            "Verminous Companion": companions.get_value(
                "Verminous", "Gold Food Effect"
            ),
            "24 Karat Foods Vault": (
                account.vault.upgrades["24 Karat Foods"].total_value
            ),
            "Jelly Obstructions": (
                obstructions["Spinine"].bonus_value
                + obstructions["Smooth Stone"].bonus_value
            ),
        }

        multis = {}
        for character in characters:
            apoc_level = account.get_best_talent_level(
                apocalypse_wow_talent_index, character
            )
            seraph_multi = (
                get_seraph_cosmos_multi(cultism_level, character.summoning_level)
                if seraph_unlocked
                else 1
            )
            character_sources = {
                "Haungry For Gold Talent": character.get_talent_value(
                    haungry_for_gold_talent_index
                ),
                "Shimmeron Bubble": account.alchemy_bubbles.get_class_bubble_value(
                    character.base_class, "Shimmeron"
                ),
                "Beanbie Major Star Sign": beanbie.value_for(
                    character, 20, infinite_levels, seraph_multi
                ),
                "Apocalypse Wow Talent": lava_func(
                    apoc_talent["funcX"],
                    apoc_level,
                    apoc_talent["x1"],
                    apoc_talent["x2"],
                )
                * wow_maps,
            }
            multis[character.character_index] = GoldenFoodMulti(
                outer, family, sources | character_sources
            )
        return multis

    @cached_property
    def golden_food_multi(self) -> float:
        # Per character, section shows the best
        return max((multi.total for multi in self.character_multis.values()), default=1)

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

    def _get_character_foods(
        self, character, effect: str
    ) -> tuple[GoldenFood | None, BeanstalkDeposit | None]:
        key = (character.character_index, effect)
        if key not in self._character_foods:
            multi = self.character_multis[character.character_index].total
            worn = get_worn_golden_food(character, effect, multi)
            deposit = self.get_deposit_for_effect(effect)
            if deposit:
                deposit = BeanstalkDeposit(
                    deposit.name, deposit.tier, self, character.character_index
                )
            self._character_foods[key] = (worn, deposit)
        return self._character_foods[key]

    def get_golden_food_bonus(self, character, effect: str) -> float:
        # "GoldFoodBonuses" in source: worn plus Beanstalk. Last updated in v2.531.0
        worn, deposit = self._get_character_foods(character, effect)
        worn_value = worn.bonus_value if worn else 0
        return worn_value + (deposit.bonus_value if deposit else 0)

    def get_golden_food_bonus_advice(self, character, effect: str) -> list[Advice]:
        multi = self.character_multis[character.character_index].total
        worn, deposit = self._get_character_foods(character, effect)
        advices = []
        if worn:
            advices.append(worn.get_bonus_advice(worn=True))
        if deposit:
            advices.append(deposit.get_bonus_advice())
        advices.append(Advice(
            label=f"{{{{Beanstalk|#beanstalk}}}} - Golden Food Multi: "
            f"{round_and_trim(multi)}x",
            picture_class="beanstalk",
        ))
        return advices
