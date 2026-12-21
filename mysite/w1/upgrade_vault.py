from consts.consts_autoreview import break_you_best, build_subgroup_label
from consts.progression_tiers import vault_progressionTiers, true_max_tiers
from models.general.session_data import session_data

from models.advice.advice import Advice
from models.advice.advice_section import AdviceSection
from models.advice.advice_group import AdviceGroup
from utils.misc.add_subgroup_if_available_slot import add_subgroup_if_available_slot
from utils.logging import get_logger


logger = get_logger(__name__)

def getProgressionTiersAdviceGroup() -> tuple[AdviceGroup, int, int, int]:
    vault_AdviceDict = {
        'Tiers': {},
    }
    optional_tiers = 0
    true_max = true_max_tiers['Upgrade Vault']
    max_tier = true_max - optional_tiers
    tier_Vault = 0

    upgrades = session_data.account.vault.upgrades

    for tier_number, requirements in vault_progressionTiers.items():
        subgroup_label = build_subgroup_label(tier_number, max_tier)

        # 'Include' and 'Exclude' tiers target base_max_level, not max_level:
        # Glimbo trades raise max_level without limit, unlike the tier costs
        if 'Include' in requirements:
            for upgrade_name in requirements['Include']:
                upgrade_details = upgrades[upgrade_name]
                if upgrade_details.level < upgrade_details.base_max_level:
                    add_subgroup_if_available_slot(vault_AdviceDict['Tiers'], subgroup_label)
                    if subgroup_label in vault_AdviceDict['Tiers']:
                        vault_AdviceDict['Tiers'][subgroup_label].append(
                            upgrade_details.get_tier_advice(
                                session_data.account.vault.total_upgrades,
                                upgrade_details.base_max_level,
                            )
                        )
        elif 'Levels' in requirements:
            for upgrade_name, target_level in requirements['Levels'].items():
                upgrade_details = upgrades[upgrade_name]
                if upgrade_details.level < min(target_level, upgrade_details.max_level):
                    add_subgroup_if_available_slot(vault_AdviceDict['Tiers'], subgroup_label)
                    if subgroup_label in vault_AdviceDict['Tiers']:
                        vault_AdviceDict['Tiers'][subgroup_label].append(
                            upgrade_details.get_tier_advice(session_data.account.vault.total_upgrades, target_level)
                        )
        elif 'Exclude' in requirements:
            max_index = requirements.get('Max Index', len(upgrades))
            for upgrade_name, upgrade_details in session_data.account.vault.upgrades.items():
                if upgrade_name not in requirements['Exclude'] and upgrade_details.index <= max_index:
                    if upgrade_details.level < upgrade_details.base_max_level:
                        add_subgroup_if_available_slot(vault_AdviceDict['Tiers'], subgroup_label)
                        if subgroup_label in vault_AdviceDict['Tiers']:
                            vault_AdviceDict['Tiers'][subgroup_label].append(
                                upgrade_details.get_tier_advice(
                                    session_data.account.vault.total_upgrades,
                                    upgrade_details.base_max_level,
                                )
                            )

        if subgroup_label not in vault_AdviceDict['Tiers'] and tier_Vault == tier_number - 1:
            tier_Vault = tier_number

    tiers_ag = AdviceGroup(
        tier=tier_Vault,
        pre_string='Progression Tiers',
        advices=vault_AdviceDict['Tiers']
    )

    overall_SectionTier = min(true_max, tier_Vault)
    return tiers_ag, overall_SectionTier, max_tier, true_max


def getVaultUpgradesAdviceGroup():
    upgrades_AdviceDict = {}

    #Upgrades
    upgrades_AdviceDict['Upgrades'] = [session_data.account.vault.get_upgrade_advice(upgrade_name, link_to_section=False) for upgrade_name in session_data.account.vault.upgrades.keys()]
    upgrades_AdviceDict['Upgrades'].insert(0, Advice(
        label=f"Total Vault Upgrades: {session_data.account.vault.total_upgrades:,}",
        picture_class='upgrade-vault',
    ))

    for subgroup in upgrades_AdviceDict:
        for advice in upgrades_AdviceDict[subgroup]:
            advice.mark_advice_completed()

    upgrades_ag = AdviceGroup(
        tier='',
        pre_string='Vault Upgrades',
        advices=upgrades_AdviceDict,
        informational=True
    )
    upgrades_ag.remove_empty_subgroups()
    return upgrades_ag


def getVaultAdviceSection() -> AdviceSection:
    #Generate AdviceGroups
    vault_AdviceGroupDict = {}
    vault_AdviceGroupDict['Tiers'], overall_SectionTier, max_tier, true_max = getProgressionTiersAdviceGroup()
    vault_AdviceGroupDict['Upgrades'] = getVaultUpgradesAdviceGroup()

    #Generate AdviceSection
    tier_section = f"{overall_SectionTier}/{max_tier}"
    vault_AdviceSection = AdviceSection(
        name='Upgrade Vault',
        tier=tier_section,
        pinchy_rating=overall_SectionTier,
        max_tier=max_tier,
        true_max_tier=true_max,
        header=f"Best Upgrade Vault tier met: {tier_section}{break_you_best if overall_SectionTier >= max_tier else ''}",
        picture='data/VaultBut.png',
        groups=vault_AdviceGroupDict.values(),
    )

    return vault_AdviceSection
