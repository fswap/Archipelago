from typing import Any, Dict

from Options import Accessibility, ProgressionBalancing
from .options import GoalOption, FinalBossOrder, KeyItemShards, ExcludeDungeonBosses, WorldLogic, DeathlessRouting, RegionSoftLogic, SeparateProgression,\
        GreatRunesRequiredLeyndell, GreatRunesRequiredMountain, GreatRunesRequiredErdtree,\
        RoyalAccess,\
        StoneswordMasterKey,SeperateImbuedKey,\
        EnemyRando, RandomEnemyPresetOption,\
        MergeAllBosses, RestrictiveBossPlacement, RykardEncounter, BossScalingPercent, DisableGargoylePoisonCloudDamage, NightBosses,\
        DungeonSweep,\
        MaterialRando,\
        RandomizeStartingLoadout, RandomizeStartingKeepsakes,\
        RequireOneHandedStartingWeapons, RemoveWeaponAndSpellRequirements, NoEquipLoadOption, ReduceNonSomberUpgradeCost, WeaponBanList, AddRandomWeaponDrops,\
        SnowFast,\
        AutoEquipOption, AutoUpgradeOption,\
        DeathLink, DeathLinkAmnesty,\
        TrapsInShop, TotalTrapCount,\
        NGPlusTrapChance, StatusTrapChance, BlindnessTrapChance, BlizzardTrapChance, HeavyTrapChance,\
        EnableTarnishedPack, EnableDLC,\
        AddDLCItems, AddBaseItems,\
        DLCMessmerKindle, DLCScadutreeFragments,\
        DLCTimingOption,\
        DLCMaxLevelWeapons,\
        DLCAbyssalTorrent,\
        DLCSpiritspringStones,\
        DLCStart, DLCStartingItems, DLCStartingShop, DLCCarePackage, DLCInitialRuneLevel,\
        CraftingKitOption, PhysickFlaskOption, MapOption, SmithingBellBearingOption,\
        SmoothUpgradeItems, SmoothRuneItems,\
        SpellShopSpellsOnly,\
        EarlyLegacyDungeonsEarly,\
        EarlyItems, LocalItemOnly,\
        ERExcludeLocations, ExcludedLocationBehaviorOption, MissableLocationBehaviorOption,\
        ERPriorityLocationGroups, ERImportantAtPriorityOnly, ERImportantAtPriorityEarly, OtherWorldUsefulAtPriority, NoFillerAtPriority,\
        FlaskUpgradesAtPriority, WhetbladesAtPriority, ScaduAtPriority, TalismanPouchesAtPriority, CrystalTearsAtPriority, MemoryStonesAtPriority, RemembrancesAtPriority

template = {
    "progression_balancing":                ProgressionBalancing.default,
    "accessibility":                        Accessibility.option_full,
    "goal":                                 GoalOption,
    "final_boss_order":                     FinalBossOrder,
    "key_item_shards":                      KeyItemShards,
    "exclude_dungeon":                      ExcludeDungeonBosses,
    "world_logic":                          WorldLogic,
    "deathless":                            DeathlessRouting,
    "soft_logic":                           RegionSoftLogic,
    "separate_progression":                 SeparateProgression,
    "great_runes_required_leyndell":        GreatRunesRequiredLeyndell,
    "great_runes_required_mountain":        GreatRunesRequiredMountain,
    "great_runes_required_erdtree":         GreatRunesRequiredErdtree,
    "royal_access":                         RoyalAccess,
    "use_master_key":                       StoneswordMasterKey,
    "seperate_imbued_key":                  SeperateImbuedKey,
    
    "enable_tp_dlc":                        EnableTarnishedPack,
    "enable_dlc":                           EnableDLC,
    "add_dlc_items":                        AddDLCItems,
    "dlc_start":                            DLCStart,
    "add_base_items":                       AddBaseItems,
    "dlc_starting_items":                   DLCStartingItems,
    "dlc_starting_shop":                    DLCStartingShop,
    "dlc_care_package":                     DLCCarePackage,
    "dlc_initial_rune_level":               DLCInitialRuneLevel,
    "dlc_messmer_kindle":                   DLCMessmerKindle,
    "dlc_scadutree_fragments":              DLCScadutreeFragments,
    "dlc_timing":                           DLCTimingOption,
    "dlc_max_level_weapons":                DLCMaxLevelWeapons,
    "dlc_abyssal_torrent":                  DLCAbyssalTorrent,
    "spiritspring_stones":                  DLCSpiritspringStones,
    
    "enemy_rando":                          EnemyRando,
    "merge_bosses":                         MergeAllBosses,
    "restrictive_bosses":                   RestrictiveBossPlacement,
    "rykard_encounter":                     RykardEncounter,
    "boss_scaling_percent":                 BossScalingPercent,
    "disable_gargoyle_poison_cloud_damage": DisableGargoylePoisonCloudDamage,
    "night_bosses":                         NightBosses,
    "dungeon_sweep":                        DungeonSweep,
    "random_enemy_preset":                  RandomEnemyPresetOption,
    "material_rando":                       MaterialRando,
    "death_link":                           DeathLink,
    "death_link_amnesty":                   DeathLinkAmnesty,
    
    "traps_in_shop":                        TrapsInShop,
    "total_trap_count":                     TotalTrapCount,
    "ngplus_trap_chance":                   NGPlusTrapChance,
    "status_trap_chance":                   StatusTrapChance,
    "blindness_trap_chance":                BlindnessTrapChance,
    "blizzard_trap_chance":                 BlizzardTrapChance,
    "heavy_trap_chance":                    HeavyTrapChance,

    "random_start":                         RandomizeStartingLoadout,
    "randomize_starting_keepsakes":         RandomizeStartingKeepsakes,
    "require_one_handed_starting_weapons":  RequireOneHandedStartingWeapons,
    "remove_weapon_and_spell_requirements": RemoveWeaponAndSpellRequirements,
    "no_equip_load":                        NoEquipLoadOption,
    "reduce_non_somber_upgrade_cost":       ReduceNonSomberUpgradeCost,
    "random_drops":                         AddRandomWeaponDrops,
    "weapon_ban_list":                      WeaponBanList,
    "snowfast":                             SnowFast,
    "auto_equip":                           AutoEquipOption,
    "auto_upgrade":                         AutoUpgradeOption,
    
    "crafting_kit_option":                  CraftingKitOption,
    "physick_flask_option":                 PhysickFlaskOption,
    "map_option":                           MapOption,
    "smithing_bell_bearing_option":         SmithingBellBearingOption,
    "smooth_upgrade_items":                 SmoothUpgradeItems,
    "smooth_rune_items":                    SmoothRuneItems,
    "spell_shop_spells_only":               SpellShopSpellsOnly,
    "early_legacy_dungeons":                EarlyLegacyDungeonsEarly,
    
    "priority_location_groups":             ERPriorityLocationGroups,
    "important_at_priority_only":           ERImportantAtPriorityOnly,
    "important_at_priority_early":          ERImportantAtPriorityEarly,
    "other_world_useful_at_priority":       OtherWorldUsefulAtPriority,
    "no_filler_at_priority":                NoFillerAtPriority,
    "flask_at_priority":                    FlaskUpgradesAtPriority,
    "whetblades_at_priority":               WhetbladesAtPriority,
    "scadu_at_priority":                    ScaduAtPriority,
    "talisman_pouches_at_priority":         TalismanPouchesAtPriority,
    "crystal_tears_at_priority":            CrystalTearsAtPriority,
    "memory_stones_at_priority":            MemoryStonesAtPriority,
    "remembrances_at_priority":             RemembrancesAtPriority,
    
    "early_items":                          EarlyItems.default,
    "local_item_only":                      LocalItemOnly.default,
    "exclude_locations":                    ERExcludeLocations.default,
    "excluded_location_behavior":           ExcludedLocationBehaviorOption,
    "missable_location_behavior":           MissableLocationBehaviorOption,
}

all_random_options = {
    "progression_balancing":                "random-range-25-75",
    "accessibility":                        "random",
    "goal":                                 ["Random"],
    "final_boss_order":                     "random",
    "key_item_shards":                      {"Random": True},
    "exclude_dungeon":                      "random",
    "world_logic":                          "random",
    "soft_logic":                           "random",
    "separate_progression":                 "random",
    "great_runes_required_leyndell":        "random",
    "great_runes_required_mountain":        "random",
    "great_runes_required_erdtree":         "random",
    "royal_access":                         "random",
    "use_master_key":                       "random",
    
    "enable_dlc":                           "random",
    "dlc_start":                            "random",
    "dlc_starting_items":                   DLCStartingItems.default,
    "dlc_starting_shop":                    "random",
    "dlc_care_package":                     "random",
    "dlc_initial_rune_level":               "random",
    "dlc_messmer_kindle":                   "random",
    "dlc_scadutree_fragments":              "random",
    "dlc_timing":                           "random",
    "dlc_max_level_weapons":                "random",
    "dlc_abyssal_torrent":                  "random",
    "spiritspring_stones":                  "random",
    
    "enemy_rando":                          EnemyRando.option_true,
    "restrictive_bosses":                   "random",
    "rykard_encounter":                     "random",
    "boss_scaling_percent":                 "random-range-75-125",
    "disable_gargoyle_poison_cloud_damage": "random",
    "night_bosses":                         "random",
    "dungeon_sweep":                        "random",
    "random_enemy_preset":                  RandomEnemyPresetOption.default,
    "material_rando":                       "random",
    "death_link":                           DeathLink.option_false,
    
    "traps_in_shop":                        "random",
    "total_trap_count":                     "random-low",
    "ngplus_trap_chance":                   "random",
    "status_trap_chance":                   "random",
    "blindness_trap_chance":                "random",
    "blizzard_trap_chance":                 "random",
    "heavy_trap_chance":                    "random",

    "random_start":                         RandomizeStartingLoadout.option_true,
    "randomize_starting_keepsakes":         RandomizeStartingKeepsakes.option_true,
    "require_one_handed_starting_weapons":  "random",
    "remove_weapon_and_spell_requirements": "random",
    "no_equip_load":                        "random",
    "reduce_non_somber_upgrade_cost":       "random",
    "weapon_ban_list":                      {"Random"},
    "snowfast":                             "random",
    "auto_equip":                           "random",
    "auto_upgrade":                         "random",
    
    "crafting_kit_option":                  CraftingKitOption.option_randomize,
    "physick_flask_option":                 PhysickFlaskOption.option_randomize,
    "map_option":                           MapOption.option_randomize,
    "smithing_bell_bearing_option":         SmithingBellBearingOption.option_progression_randomize,
    "smooth_upgrade_items":                 SmoothUpgradeItems.option_false,
    "smooth_rune_items":                    SmoothRuneItems.option_false,
    "spell_shop_spells_only":               "random",
    "early_legacy_dungeons":                "random",
    "priority_location_groups":             ["Random Groups"],
    "important_at_priority_only":           ERImportantAtPriorityOnly.default,
    "useful_at_priority":                   "random",
    "flask_at_priority":                    "random",
    "whetblades_at_priority":               "random",
    "scadu_at_priority":                    "random",
    "talisman_pouches_at_priority":         "random",
    "crystal_tears_at_priority":            "random",
    "memory_stones_at_priority":            "random",
    "remembrances_at_priority":             "random",
    "local_item_only":                      LocalItemOnly.default,
    "exclude_locations":                    ERExcludeLocations.default,
}

great_rune_hunt = {
    "progression_balancing":                60,
    "accessibility":                        Accessibility.option_full,
    "goal":                                 ["Leyndell, Royal Capital Boss"],
    "exclude_dungeon":                      ExcludeDungeonBosses.default,
    "world_logic":                          WorldLogic.option_region_lock,
    "soft_logic":                           RegionSoftLogic.option_true,
    "great_runes_required_leyndell":        3,
    "great_runes_required_mountain":        -1,
    "great_runes_required_erdtree":         0,
    "royal_access":                         RoyalAccess.option_true,
    "use_master_key":                       StoneswordMasterKey.default,
    
    "enable_dlc":                           EnableDLC.option_false,
    
    "enemy_rando":                          EnemyRando.option_true,
    "restrictive_bosses":                   RestrictiveBossPlacement.option_true,
    "rykard_encounter":                     RykardEncounter.option_true,
    "boss_scaling_percent":                 BossScalingPercent.default,
    "disable_gargoyle_poison_cloud_damage": DisableGargoylePoisonCloudDamage.default,
    "night_bosses":                         NightBosses.option_always_on,
    "dungeon_sweep":                        DungeonSweep.option_true,
    "random_enemy_preset":                  RandomEnemyPresetOption.default,
    "material_rando":                       MaterialRando.option_true,
    "death_link":                           DeathLink.option_false,

    "random_start":                         RandomizeStartingLoadout.option_true,
    "randomize_starting_keepsakes":         RandomizeStartingKeepsakes.option_true,
    "require_one_handed_starting_weapons":  RequireOneHandedStartingWeapons.option_false,
    "remove_weapon_and_spell_requirements": RemoveWeaponAndSpellRequirements.option_false,
    "no_equip_load":                        NoEquipLoadOption.option_false,
    "reduce_non_somber_upgrade_cost":       ReduceNonSomberUpgradeCost.option_true,
    "snowfast":                             SnowFast.option_false,
    "auto_equip":                           AutoEquipOption.option_false,
    "auto_upgrade":                         AutoUpgradeOption.option_true,
    
    "smithing_bell_bearing_option":         SmithingBellBearingOption.option_do_not_randomize,
    "smooth_upgrade_items":                 SmoothUpgradeItems.option_false,
    "smooth_rune_items":                    SmoothRuneItems.option_false,
    "spell_shop_spells_only":               SpellShopSpellsOnly.option_true,
    "early_legacy_dungeons":                EarlyLegacyDungeonsEarly.option_true,
    "local_item_only":                      LocalItemOnly.default,
    "exclude_locations":                    ["Hidden", "Drop", "Dungeon", "Post Leyndell"],
    "excluded_location_behavior":           ExcludedLocationBehaviorOption.option_omit,
    "missable_location_behavior":           MissableLocationBehaviorOption.option_forbid_useful,
}

base_game_only = {
    "progression_balancing":                ProgressionBalancing.default,
    "accessibility":                        Accessibility.option_full,
    "goal":                                 ["Final Boss"],
    "exclude_dungeon":                      ExcludeDungeonBosses.default,
    "world_logic":                          WorldLogic.option_region_lock,
    "soft_logic":                           RegionSoftLogic.option_true,
    "great_runes_required_leyndell":        2,
    "great_runes_required_mountain":        4,
    "great_runes_required_erdtree":         7,
    "royal_access":                         RoyalAccess.option_true,
    "use_master_key":                       StoneswordMasterKey.default,
    
    "enable_dlc":                           EnableDLC.option_false,
    
    "enemy_rando":                          EnemyRando.option_true,
    "restrictive_bosses":                   RestrictiveBossPlacement.option_true,
    "rykard_encounter":                     RykardEncounter.option_true,
    "boss_scaling_percent":                 BossScalingPercent.default,
    "disable_gargoyle_poison_cloud_damage": DisableGargoylePoisonCloudDamage.default,
    "night_bosses":                         NightBosses.option_always_on,
    "dungeon_sweep":                        DungeonSweep.default,
    "random_enemy_preset":                  RandomEnemyPresetOption.default,
    "material_rando":                       MaterialRando.option_true,
    "death_link":                           DeathLink.option_false,

    "random_start":                         RandomizeStartingLoadout.option_true,
    "randomize_starting_keepsakes":         RandomizeStartingKeepsakes.option_true,
    "require_one_handed_starting_weapons":  RequireOneHandedStartingWeapons.option_false,
    "remove_weapon_and_spell_requirements": RemoveWeaponAndSpellRequirements.option_false,
    "no_equip_load":                        NoEquipLoadOption.option_false,
    "reduce_non_somber_upgrade_cost":       ReduceNonSomberUpgradeCost.option_true,
    "snowfast":                             SnowFast.option_true,
    "auto_equip":                           AutoEquipOption.option_false,
    "auto_upgrade":                         AutoUpgradeOption.option_true,
    
    "smithing_bell_bearing_option":         SmithingBellBearingOption.option_do_not_randomize,
    "smooth_upgrade_items":                 SmoothUpgradeItems.option_true,
    "smooth_rune_items":                    SmoothRuneItems.option_true,
    "spell_shop_spells_only":               SpellShopSpellsOnly.option_true,
    "early_legacy_dungeons":                EarlyLegacyDungeonsEarly.option_true,
    "priority_location_groups":             ["Key Items", "Boss Reward", "Seedtree", "Map", "Church", "Shop"],
    "local_item_only":                      LocalItemOnly.default,
    "exclude_locations":                    ERExcludeLocations.default,
    "excluded_location_behavior":           ExcludedLocationBehaviorOption.option_forbid_useful,
    "missable_location_behavior":           MissableLocationBehaviorOption.option_forbid_useful,
}

base_game_only_add_dlc = base_game_only.copy()
base_game_only_add_dlc.update({"add_dlc_items": 'true', "enable_dlc": 'true'})

dlc_only = {
    "progression_balancing":                ProgressionBalancing.default,
    "accessibility":                        Accessibility.option_full,
    "goal":                                 ["DLC Final Boss"],
    "exclude_dungeon":                      ExcludeDungeonBosses.default,
    "world_logic":                          WorldLogic.option_region_lock,
    "soft_logic":                           RegionSoftLogic.default,
    
    "enable_dlc":                           EnableDLC.option_true,
    "dlc_start":                            DLCStart.option_true,
    "dlc_starting_items":                   ["Sacred Tears", "Golden Seeds", "Talisman Pouches", "Memory Stones", "Whetblades", "Upgrade Bell Bearings"], # , "Physick Flask"
    "dlc_starting_shop":                    DLCStartingShop.option_true,
    "dlc_care_package":                     DLCCarePackage.option_false,
    "dlc_initial_rune_level":               90,
    "dlc_messmer_kindle":                   DLCMessmerKindle.option_normal,
    "dlc_scadutree_fragments":              DLCScadutreeFragments.option_normal,
    "dlc_timing":                           DLCTimingOption.option_mid,
    "dlc_max_level_weapons":                DLCMaxLevelWeapons.option_true,
    "dlc_abyssal_torrent":                  DLCAbyssalTorrent.option_true,
    "spiritspring_stones":                  DLCSpiritspringStones.option_true,
    
    "enemy_rando":                          EnemyRando.option_true,
    "restrictive_bosses":                   RestrictiveBossPlacement.option_true,
    "rykard_encounter":                     RykardEncounter.option_true,
    "boss_scaling_percent":                 BossScalingPercent.default,
    "disable_gargoyle_poison_cloud_damage": DisableGargoylePoisonCloudDamage.default,
    "night_bosses":                         NightBosses.default,
    "dungeon_sweep":                        DungeonSweep.option_true,
    "random_enemy_preset":                  RandomEnemyPresetOption.default,
    "material_rando":                       MaterialRando.option_true,
    "death_link":                           DeathLink.option_false,

    "random_start":                         RandomizeStartingLoadout.option_true,
    "randomize_starting_keepsakes":         RandomizeStartingKeepsakes.option_true,
    "require_one_handed_starting_weapons":  RequireOneHandedStartingWeapons.option_false,
    "remove_weapon_and_spell_requirements": RemoveWeaponAndSpellRequirements.option_false,
    "no_equip_load":                        NoEquipLoadOption.option_false,
    "reduce_non_somber_upgrade_cost":       ReduceNonSomberUpgradeCost.option_true,
    "snowfast":                             SnowFast.default,
    "auto_equip":                           AutoEquipOption.option_false,
    "auto_upgrade":                         AutoUpgradeOption.option_true,
    
    "smithing_bell_bearing_option":         SmithingBellBearingOption.default,
    "smooth_upgrade_items":                 SmoothUpgradeItems.option_false,
    "smooth_rune_items":                    SmoothRuneItems.option_false,
    "spell_shop_spells_only":               SpellShopSpellsOnly.default,
    "early_legacy_dungeons":                EarlyLegacyDungeonsEarly.default,
    "priority_location_groups":             ["DLC Boss Reward", "Fragment", "Revered", "DLC Key Items", "DLC Map", "DLC Shop"],
    
    "early_items":                          {"Scadutree Fragment": 7},
    "local_item_only":                      LocalItemOnly.default,
    "exclude_locations":                    {"Hidden", "Dungeon"},
    "excluded_location_behavior":           ExcludedLocationBehaviorOption.option_forbid_useful,
    "missable_location_behavior":           MissableLocationBehaviorOption.option_forbid_useful,
}

dlc_only_add_base = dlc_only.copy()
dlc_only_add_base.update({"add_base_items": 'true'})

base_dlc = {
}

all_bosses = {
    "progression_balancing":                ProgressionBalancing.default,
    "accessibility":                        Accessibility.option_full,
    "goal":                                 ["All Base Boss", "All DLC Boss"],
    "exclude_dungeon":                      ExcludeDungeonBosses.option_false,
    "world_logic":                          WorldLogic.option_region_lock,
    "soft_logic":                           RegionSoftLogic.option_true,
    "great_runes_required_leyndell":        2,
    "great_runes_required_mountain":        4,
    "great_runes_required_erdtree":         7,
    "royal_access":                         RoyalAccess.option_true,
    "use_master_key":                       StoneswordMasterKey.default,
    
    "enable_dlc":                           EnableDLC.option_true,
    "dlc_start":                            DLCStart.default,
    "dlc_starting_items":                   [],
    "dlc_starting_shop":                    DLCStartingShop.option_false,
    "dlc_care_package":                     DLCCarePackage.option_false,
    "dlc_initial_rune_level":               DLCInitialRuneLevel.default,
    "dlc_messmer_kindle":                   DLCMessmerKindle.option_not_base,
    "dlc_scadutree_fragments":              DLCScadutreeFragments.option_not_base,
    "dlc_timing":                           DLCTimingOption.option_late,
    "dlc_max_level_weapons":                DLCMaxLevelWeapons.option_false,
    "dlc_abyssal_torrent":                  DLCAbyssalTorrent.option_true,
    "spiritspring_stones":                  DLCSpiritspringStones.option_true,
    
    "enemy_rando":                          EnemyRando.option_true,
    "restrictive_bosses":                   RestrictiveBossPlacement.option_true,
    "rykard_encounter":                     RykardEncounter.option_true,
    "boss_scaling_percent":                 BossScalingPercent.default,
    "disable_gargoyle_poison_cloud_damage": DisableGargoylePoisonCloudDamage.default,
    "night_bosses":                         NightBosses.option_always_on,
    "dungeon_sweep":                        DungeonSweep.option_true,
    "random_enemy_preset":                  RandomEnemyPresetOption.default,
    "material_rando":                       MaterialRando.option_true,
    "death_link":                           DeathLink.option_false,

    "random_start":                         RandomizeStartingLoadout.option_true,
    "randomize_starting_keepsakes":         RandomizeStartingKeepsakes.option_true,
    "require_one_handed_starting_weapons":  RequireOneHandedStartingWeapons.option_false,
    "remove_weapon_and_spell_requirements": RemoveWeaponAndSpellRequirements.option_false,
    "no_equip_load":                        NoEquipLoadOption.option_false,
    "reduce_non_somber_upgrade_cost":       ReduceNonSomberUpgradeCost.option_true,
    "snowfast":                             SnowFast.option_true,
    "auto_equip":                           AutoEquipOption.option_false,
    "auto_upgrade":                         AutoUpgradeOption.option_true,
    
    "smithing_bell_bearing_option":         SmithingBellBearingOption.option_progression_randomize,
    "smooth_upgrade_items":                 SmoothUpgradeItems.option_true,
    "smooth_rune_items":                    SmoothRuneItems.option_true,
    "spell_shop_spells_only":               SpellShopSpellsOnly.option_true,
    "early_legacy_dungeons":                EarlyLegacyDungeonsEarly.option_true,
    "priority_location_groups":             ["Boss Reward", "DLC Boss Reward"],
    "important_at_priority_only":           ERImportantAtPriorityOnly.option_true,
    "flask_at_priority":                    FlaskUpgradesAtPriority.option_true,
    "scadu_at_priority":                    ScaduAtPriority.option_true,
    "talisman_pouches_at_priority":         TalismanPouchesAtPriority.option_true,
    "local_item_only":                      LocalItemOnly.default,
    "exclude_locations":                    ERExcludeLocations.default,
    "excluded_location_behavior":           ExcludedLocationBehaviorOption.option_forbid_useful,
    "missable_location_behavior":           MissableLocationBehaviorOption.option_forbid_useful,
}

pain = { # :)
    "progression_balancing":                0,
    "accessibility":                        Accessibility.option_full,
    "goal":                                 ["All Base Boss", "All DLC Boss"],
    "key_item_shards":                      { 
                                            "RustyKeyShards": {"Req": 10, "Max": 10},
                                            "RoldMedallionShards": {"Req": 10, "Max": 10},
                                            "MessmerKindlingShards": {"Req": 10, "Max": 10}
                                            },
    "exclude_dungeon":                      ExcludeDungeonBosses.option_false,
    "world_logic":                          WorldLogic.option_open_world,
    "soft_logic":                           RegionSoftLogic.option_false,
    "separate_progression":                 SeparateProgression.option_false,
    "great_runes_required_leyndell":        6,
    "great_runes_required_mountain":        -1,
    "great_runes_required_erdtree":         7,
    "royal_access":                         RoyalAccess.option_true,
    "use_master_key":                       StoneswordMasterKey.option_single_key,
    "seperate_imbued_key":                  SeperateImbuedKey.option_true,
    
    "enable_dlc":                           EnableDLC.option_true,
    "dlc_messmer_kindle":                   DLCMessmerKindle.option_normal,
    "dlc_scadutree_fragments":              DLCScadutreeFragments.option_dlc_only,
    "dlc_timing":                           DLCTimingOption.option_early,
    "dlc_max_level_weapons":                DLCMaxLevelWeapons.option_false,
    "dlc_abyssal_torrent":                  DLCAbyssalTorrent.option_false,
    "spiritspring_stones":                  DLCSpiritspringStones.option_true,
    
    "restrictive_bosses":                   RestrictiveBossPlacement.option_false,
    "rykard_encounter":                     RykardEncounter.option_false,
    # "boss_scaling_percent":                 "100-200", # doesn't work yet
    "disable_gargoyle_poison_cloud_damage": DisableGargoylePoisonCloudDamage.option_false,
    "night_bosses":                         NightBosses.option_normal,
    "dungeon_sweep":                        DungeonSweep.option_false,
    "random_enemy_preset":                  RandomEnemyPresetOption.default, # this doesn't do anything but could be funny to edit
    "death_link":                           DeathLink.option_true,
    
    "total_trap_count":                     1000,
    "ngplus_trap_chance":                   NGPlusTrapChance.option_high,
    "status_trap_chance":                   StatusTrapChance.option_high,
    "blindness_trap_chance":                BlindnessTrapChance.option_high,
    "blizzard_trap_chance":                 BlizzardTrapChance.option_high,
    "heavy_trap_chance":                    HeavyTrapChance.option_high,

    "random_start":                         RandomizeStartingLoadout.option_true,
    "randomize_starting_keepsakes":         RandomizeStartingKeepsakes.option_true,
    "require_one_handed_starting_weapons":  RequireOneHandedStartingWeapons.option_false,
    "remove_weapon_and_spell_requirements": RemoveWeaponAndSpellRequirements.option_false,
    "no_equip_load":                        NoEquipLoadOption.option_false,
    "reduce_non_somber_upgrade_cost":       ReduceNonSomberUpgradeCost.option_false,
    "snowfast":                             SnowFast.option_false,
    "auto_equip":                           AutoEquipOption.option_true,
    "auto_upgrade":                         AutoUpgradeOption.option_false,
    
    "crafting_kit_option":                  CraftingKitOption.option_randomize,
    "physick_flask_option":                 PhysickFlaskOption.option_randomize,
    "map_option":                           MapOption.option_randomize,
    "smithing_bell_bearing_option":         SmithingBellBearingOption.option_randomize,
    "spell_shop_spells_only":               SpellShopSpellsOnly.option_false,
    "early_legacy_dungeons":                EarlyLegacyDungeonsEarly.option_false,
    "priority_location_groups":             [],
    "important_at_priority_only":           ERImportantAtPriorityOnly.option_false,
    
    "early_items":                          {},
    "local_item_only":                      [],
    "exclude_locations":                    [],
    "excluded_location_behavior":           ExcludedLocationBehaviorOption.option_allow_useful,
    "missable_location_behavior":           MissableLocationBehaviorOption.option_allow_useful,
}

er_options_presets: Dict[str, Dict[str, Any]] = {
    "[Random] All Random": all_random_options,
    "[Short] Great Rune Hunt": great_rune_hunt,
    "[Med] Base Game Only": base_game_only,
    "[Med] Base Game Only with DLC items": base_game_only_add_dlc,
    "[Short] DLC Only": dlc_only,
    "[Short] DLC Only with Base game items": dlc_only_add_base,
    "[Long] Base + DLC": base_dlc,
    "[V Long] All Bosses": all_bosses,
    "Don't": pain,
}