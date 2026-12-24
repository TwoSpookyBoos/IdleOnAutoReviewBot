from functools import cached_property
from math import floor, prod

from consts.consts_autoreview import EmojiType, ValueToMulti
from consts.consts_w1 import (
    get_statue_type_index_from_name,
    statue_count,
    statue_type_count,
    statue_type_dict,
    statues_dict,
)
from models.advice.advice import Advice
from models.general.character import Character
from models.general.session_data import session_data
from models.general.talents import talents
from utils.logging import get_logger
from utils.number_formatting import parse_number, round_and_trim
from utils.safer_data_handling import safe_loads, safer_convert, safer_index
from utils.text_formatting import kebab

logger = get_logger(__name__)

onyx_type_number = get_statue_type_index_from_name("Onyx")
zenith_type_number = get_statue_type_index_from_name("Zenith")
# Statue Bonanza applies to these
vault_statues = [statues_dict[i]["Name"] for i in [0, 1, 2, 6]]


class Statue:
    def __init__(
        self,
        statues: "Statues",
        info: dict,
        level: int,
        type_number: int,
        best_character: str,
    ):
        self.statues = statues
        self.name: str = info["Name"]
        self.item_name: str = info["ItemName"]
        self.effect: str = info["Effect"]
        self.base_value: float = info["BaseValue"]
        self.farmer: str = info["Farmer"]
        self.resource: str = info["Resource"]
        self.level: int = level
        self.type_number: int = type_number
        self.type: str = statue_type_dict.get(type_number, "UnknownType")
        self.image: str = kebab(f"{self.type} {self.name}")
        # A Normal statue counts the logged in character's level, `level` is the
        # highest of them
        self.best_character: str = best_character if type_number == 0 else ""

    @cached_property
    def value(self) -> float:
        # Depends on: sailing.artifacts['The Onyx Lantern'],
        # vault.upgrades['Statue Bonanza'], meritocracy[26]
        account = session_data.account
        statues = self.statues
        applied = [
            (
                account.sailing.artifacts["The Onyx Lantern"].as_multi
                if self.type_number >= onyx_type_number
                else 1
            ),
            statues._zenith_multi() if self.type_number >= zenith_type_number else 1,
            (
                account.vault.upgrades["Statue Bonanza"].total_value
                if self.name in vault_statues
                else 1
            ),
            statues._voodoo_multi(),
            # Dragon boosts every other statue
            1 if self.name == "Dragon Statue" else statues["Dragon Statue"].as_multi,
            statues._event_shop_multi(),
            ValueToMulti(account.meritocracy[26].value),
        ]
        return prod(applied, start=self.base_value * self.level)

    @property
    def as_multi(self) -> float:
        return ValueToMulti(self.value)

    def get_advice(self, link_to_section: bool = True) -> Advice:
        spacer = " " if not self.effect.startswith("%") else ""
        link = "{{ Statues|#statues }} - " if link_to_section else ""
        note = ""
        if self.best_character:
            note = f"<br>Only on {self.best_character}, the highest level"
        return Advice(
            label=f"{link}{self.type} {self.name}:"
            f"<br> +{round_and_trim(self.value):,}{spacer}{self.effect}{note}",
            picture_class=self.image,
            progression=self.level,
            goal=EmojiType.INFINITY.value,
            resource=self.resource,
        )


class Statues(dict[str, Statue]):
    def __init__(self, raw_data: dict, characters: list[Character]):
        super().__init__()
        # e.g. [2,2,2,...,0,0]
        raw_types = safe_loads(raw_data.get("StuG", []))
        if len(raw_types) != statue_count:
            raw_types += [0] * (statue_count - len(raw_types))
        raw_optlacc = safe_loads(raw_data.get("OptLacc", []))
        monolith_progress = parse_number(safer_index(raw_optlacc, 69, 0), 0)
        self.tome_drop_chance: int = safer_convert(safer_index(raw_optlacc, 200, 1), 1)
        self.onyx_unlocked: bool = (
            max(raw_types, default=0) >= onyx_type_number or monolith_progress >= 2
        )
        self.zenith_unlocked: bool = (
            max(raw_types, default=0) >= zenith_type_number or monolith_progress >= 3
        )

        # Normal statues level per character; Gold+ share across all
        levels = [0] * statue_count
        best_characters = [""] * statue_count
        for char in characters:
            try:
                raw_char_statues = safe_loads(
                    raw_data.get(f"StatueLevels_{char.character_index}")
                )
                for index, raw_statue in enumerate(raw_char_statues):
                    if index >= statue_count:
                        logger.warning(
                            f"Statue index {index} missing from statues_dict"
                        )
                        continue
                    if raw_statue[0] > levels[index]:
                        levels[index] = raw_statue[0]
                        best_characters[index] = char.character_name
            except Exception as e:
                logger.warning(
                    f"Statue levels error, Character{char.character_index}: {e}"
                )

        for index, info in statues_dict.items():
            self[info["Name"]] = Statue(
                self, info, levels[index], raw_types[index], best_characters[index]
            )

    @cached_property
    def maxed_count(self) -> int:
        return sum(statue.type_number >= statue_type_count for statue in self.values())

    @property
    def total_multi(self) -> float:
        # Depends on: sailing.artifacts['The Onyx Lantern'], meritocracy[26]
        account = session_data.account
        return prod(
            [
                self._voodoo_multi(),
                account.sailing.artifacts["The Onyx Lantern"].as_multi,
                self._zenith_multi(),
                self["Dragon Statue"].as_multi,
                self._event_shop_multi(),
                ValueToMulti(account.meritocracy[26].value),
            ]
        )

    def _voodoo_level(self) -> int:
        # Depends on: Voodoo Statufication levels
        account = session_data.account
        voodoo = talents["Voodoo Statufication"]
        # Talents under 100 get no bonus levels, so any character works
        return account.get_best_talent_level(voodoo.index, account.characters.safe[0])

    def _voodoo_multi(self) -> float:
        voodoo = talents["Voodoo Statufication"]
        return ValueToMulti(voodoo.value_at_level(self._voodoo_level()))

    def _zenith_multi(self) -> float:
        # Depends on: zenith_market['TRUE ZEN']
        true_zen = session_data.account.zenith_market["TRUE ZEN"]
        return ValueToMulti(50 + floor(true_zen.value))

    def _event_shop_multi(self) -> float:
        # Depends on: event_points_shop['Smiley Statue']
        smiley_statue = session_data.account.event_points_shop["Smiley Statue"]
        return ValueToMulti(30 * smiley_statue.owned)

    def get_multi_advices(self) -> list[Advice]:
        # Depends on: Voodoo Statufication max levels, zenith_market['TRUE ZEN'],
        # meritocracy[26], event_points_shop['Smiley Statue'],
        # vault.upgrades['Statue Bonanza']
        account = session_data.account
        voodoo = talents["Voodoo Statufication"]
        return [
            self._get_total_multi_advice(),
            voodoo.get_bonus_advice(
                "Voidwalker {{talent|#library}}",
                account.characters.get_max_talent_level(voodoo),
                "% higher Statue bonuses",
                self._voodoo_level(),
            ),
            self._get_onyx_advice(),
            self._get_zenith_advice(),
            account.zenith_market["TRUE ZEN"].get_advice(),
            account.meritocracy[26].get_bonus_advice(),
            account.event_points_shop["Smiley Statue"].get_bonus_advice(),
            self["Dragon Statue"].get_advice(link_to_section=False),
            account.vault.get_upgrade_advice("Statue Bonanza"),
        ]

    def _get_onyx_advice(self) -> Advice:
        # Depends on: sailing.artifacts['The Onyx Lantern']
        onyx_lantern = session_data.account.sailing.artifacts["The Onyx Lantern"]
        if onyx_lantern.level > 0:
            return onyx_lantern.get_bonus_advice(
                "Higher bonuses from Onyx or higher Statues"
            )
        return Advice(
            label="Onyx base bonus: 2x",
            picture_class="onyx-tools",
            progression=int(self.onyx_unlocked),
            goal=1,
        )

    def _get_zenith_advice(self) -> Advice:
        # TRUE ZEN is added to the base +50% of Zenith statues
        total = (
            f"<br>Zenith statues with TRUE ZEN: {round(self._zenith_multi(), 2):g}x"
            if self.zenith_unlocked
            else ""
        )
        return Advice(
            label=f"Zenith base bonus: +50%{total}",
            picture_class="zenith-cluster",
            progression=int(self.zenith_unlocked),
            goal=1,
        )

    def _get_total_multi_advice(self) -> Advice:
        # Depends on: vault.upgrades['Statue Bonanza']
        bonanza = session_data.account.vault.upgrades["Statue Bonanza"]
        return Advice(
            label=f"Total Multi for all statues: {round(self.total_multi, 2):g}x"
            "<br>Vault statues: "
            f"{round(self.total_multi * bonanza.total_value, 2):g}x",
            picture_class="town-marble",
        )
