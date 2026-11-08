# Effects and Rules

Buffs, debuffs and item effects are Foundry **Active Effects** with a CrawlSpace effect sheet. You don't write change keys by hand. Instead, you add **rule elements** on the effect's **Rules** tab, and the system turns them into Active Effect changes.

## The effect sheet

| Field | Meaning |
| --- | --- |
| Kind | **Buff**, **Debuff**, or a plain **Effect**. Debuffs show as conditions on tokens and frames. |
| Stacks / Max stacks | How many stacks it has, and how many it can reach. |
| Duration | Foundry's duration. You can also enter duration text such as `2 days 3 hours` or a special duration (until a safe room, a long rest, leaving the floor, or being healed). |
| Required Rank | On a skill or spell: the effect only works once the skill reaches this rank. |
| Applies to the owner | Off means the effect is for targets. Drag it onto a target's sheet or token, or use the crosshair on the item's card. |
| On self when cast | Applies to the caster when the spell is cast. |
| Cast at Rank | The rank the spell was cast at, for formulas. |

When an item's effect applies to its owner, it is active while the item is held. Weapons, equipment and tattoos must also be equipped.

## Rule elements

Click **New Rule Element** and pick a type. Each one has its own fields. **Edit as JSON** is there for anything the form doesn't cover.

| Category | Rules |
| --- | --- |
| Stats | Enhanced Stat Bonus, Base Stat Bonus, Stat Modifier, Stat Percent, Modifier Loss |
| Skills & spells | Enhanced / Base Skill Rank, Enhanced / Base Spell Rank, Rank Cap, Inherent Spell |
| Attacks | Damage Bonus, Armor Piercing, Advantage / Disadvantage (attack rolls, checks, Evade rolls, or attacks against you) |
| Damage response | Damage Type Resistance / Vulnerability / Immunity, Condition Immunity, Shield, Magic Damage Cap, Half Area Damage, Clean Up Damage |
| Health | Health Bonus, Health Regeneration |
| Mana | Mana, Mana Regeneration |
| Defenses and movement | Damage Reduction, Evade, Move, Step, Extra Actions, Hotlist Slots |
| Special | Light, Raise as Minion, Apply Condition, Note, Custom |

Some fields take a skill or spell. You can pick one, type its name, or drop one from a sheet or compendium.

### Triggers

A rule can wait for a trigger instead of always applying.

**Your roll:**

- Critical Success, Amazing Success, Success, or any success;
- Fail, Major Fail, Critical Fail, or any fail.

**An attack against you:**

- you are targeted;
- you are hit (any, normal, amazing or critical);
- it misses you (any, normal, major or critical).

**Other events:**

- you take health slot damage;
- you are healed;
- you start Dying;
- each Clean Up.

Triggered rules can fire before or after the roll resolves. They can apply to yourself or to the other side (your target or your attacker).

## Debuffs

Debuffs replace Foundry's core status effects. A debuff:

- stacks up to its maximum;
- can deal Clean Up damage each round;
- applies its check penalty to rolls;
- has no effect on creatures immune to it.

## Race, class and background builds

A race, class or background item has a **Build** tab:

- **Point budget.** Races get 25 points and classes 30, plus up to 5 from detriments. Unspent points are lost.
- **Stat adjustments.** Each +1 costs a point, and every 2 points of stat penalties earn 1 back. DR costs 2 points per +1, up to +3.
- **Skill and spell bonuses.**
  - Standard and passive ranks cost 2 points each.
  - Unusual or racial skill ranks cost 4.
  - A class can grant at most 5 passive ranks.
- **Skill penalties.** These earn points back. A penalty must apply to an existing skill and can't exceed its rank.
- **Benefits and detriments.** Pick from templates. Some templates have a built-in mechanic: rank cap 20, skill bonuses, resistances, immunities, vulnerabilities, and advancement bonuses or advantage.

The build's stat, skill, spell and DR bonuses go on the item's **Build** effect automatically. A build that breaks a rule can still be saved for the GM to review.
