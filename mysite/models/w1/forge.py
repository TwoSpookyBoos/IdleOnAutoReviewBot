from functools import cached_property
from math import ceil, floor

from consts.consts_autoreview import ValueToMulti
from consts.consts_w1 import forge_upgrades_dict
from consts.w1.forge import (
    bar_ore_costs,
    base_ore_capacity,
    godshard_card_ore_capacity_per_star,
    max_ore_capacity,
    skill_mastery_ore_capacity,
    skill_mastery_smithing_levels,
    vitamin_d_ore_capacity,
)
from models.advice.advice import Advice
from models.general.session_data import session_data
from utils.safer_data_handling import safe_loads, safer_convert, safer_index


class ForgeUpgrade:
    def __init__(self, index: int, info: dict, purchased: int):
        self.index: int = index
        self.name: str = info['UpgradeName']
        self.max_purchases: int = info['MaxPurchases']
        self.purchased: int = purchased

    @property
    def maxed(self) -> bool:
        return self.purchased >= self.max_purchases

    def get_advice(self) -> Advice:
        return Advice(
            label=self.name,
            picture_class='forge-upgrades',
            progression=self.purchased,
            goal=self.max_purchases,
        )


class ForgeUpgrades(dict[str, ForgeUpgrade]):
    def __init__(self, raw_data: dict):
        super().__init__()
        raw_forge_upgrades = safe_loads(raw_data.get('ForgeLV', []))
        for index, info in forge_upgrades_dict.items():
            purchased = safer_convert(safer_index(raw_forge_upgrades, index, 0), 0)
            self[info['UpgradeName']] = ForgeUpgrade(index, info, purchased)

    @property
    def skill_mastery_active(self) -> bool:
        # Depends on: rift['SkillMastery'], characters.all_skills['Smithing']
        account = session_data.account
        return (
            account.rift["SkillMastery"].unlocked
            and sum(account.characters.all_skills["Smithing"])
            >= skill_mastery_smithing_levels
        )

    @cached_property
    def total_ore_capacity(self) -> int:
        # Depends on: arcade[26], cards['Godshard Ore'], stamps['Forge Stamp'],
        # bribes['Forge Cap Smuggling'], vault.upgrades['Beeg Forge'],
        # caverns Cosmos majik 'Beeg Beeg Forge', achievements['Vitamin D-licious']
        account = session_data.account
        godshard_stars = next(
            c.getStars() for c in account.cards if c.name == "Godshard Ore"
        )
        majik_beeg_forge = account.caverns.villagers["Cosmos"].majiks.idleon[
            "Beeg Beeg Forge"
        ].value
        vitamin_d_complete = account.achievements["Vitamin D-licious"].complete
        group_a = ValueToMulti(
            account.arcade[26].value
            + godshard_card_ore_capacity_per_star * (godshard_stars + 1)
        )
        group_b = ValueToMulti(account.stamps["Forge Stamp"].total_value)
        group_c = ValueToMulti(
            account.bribes["Forge Cap Smuggling"].bonus
            + account.vault.upgrades["Beeg Forge"].total_value
        )
        group_d = ValueToMulti(
            vitamin_d_ore_capacity * vitamin_d_complete
            + skill_mastery_ore_capacity * self.skill_mastery_active
        )
        return ceil(
            min(
                max_ore_capacity,
                (base_ore_capacity + self.ore_capacity)
                * group_a
                * group_b
                * group_c
                * group_d
                * majik_beeg_forge,
            )
        )

    def get_vitamin_d_advice(self) -> Advice:
        # Depends on: achievements['Vitamin D-licious']
        complete = session_data.account.achievements["Vitamin D-licious"].complete
        value = vitamin_d_ore_capacity * complete
        return Advice(
            label=f"{{{{ Achievements|#achievements }}}} - Vitamin D-licious: "
                  f"+{value}/{vitamin_d_ore_capacity}%",
            picture_class='vitamin-d-licious',
            progression=int(complete),
            goal=1,
        )

    def get_skill_mastery_advice(self) -> Advice:
        # Depends on: rift['SkillMastery'], characters.all_skills['Smithing']
        account = session_data.account
        value = (
            skill_mastery_ore_capacity * self.skill_mastery_active
            * account.rift["SkillMastery"].unlocked
        )
        return Advice(
            label=f"{{{{ Rift|#rift }}}} - Skill Mastery at "
                  f"{skill_mastery_smithing_levels} Smithing: "
                  f"+{value}/{skill_mastery_ore_capacity}%",
            picture_class='smithing',
            progression=sum(account.characters.all_skills["Smithing"]),
            goal=skill_mastery_smithing_levels,
        )

    def get_total_capacity_advice(self) -> Advice:
        return Advice(
            label=f"Total Capacity: {self.total_ore_capacity:,}",
            picture_class='empty-forge-slot',
        )

    def get_bar_advice(self) -> list[Advice]:
        advices = []
        for bar_name, ore_cost in bar_ore_costs.items():
            leftover = self.total_ore_capacity % ore_cost
            next_bar = ore_cost - leftover if leftover > 0 else ore_cost
            advices.append(Advice(
                label=f"{floor(self.total_ore_capacity / ore_cost):,} {bar_name}s."
                      f"<br>{next_bar:,} cap to next bar",
                picture_class=bar_name,
                progression=ore_cost - next_bar,
                goal=ore_cost,
            ))
        return advices

    @cached_property
    def total_purchased(self) -> int:
        return sum(upgrade.purchased for upgrade in self.values())

    @staticmethod
    def _ore_capacity_at(purchased: int) -> float:
        return (2 + 0.5 * (purchased - 1)) * purchased * 10

    @cached_property
    def ore_capacity(self) -> float:
        return self._ore_capacity_at(self['Ore Capacity Boost'].purchased)

    def get_ore_capacity_advice(self) -> Advice:
        upgrade = self['Ore Capacity Boost']
        return Advice(
            label=f"Forge Upgrade: {upgrade.name}: "
                  f"+{int(self.ore_capacity)}/{int(self._ore_capacity_at(upgrade.max_purchases))}",
            picture_class='forge-upgrades',
            progression=upgrade.purchased,
            goal=upgrade.max_purchases,
        )
