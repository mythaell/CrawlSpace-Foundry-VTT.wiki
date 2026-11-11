Damage and healing formulas are Foundry dice formulas with a few CrawlSpace words added. This page covers where formulas go, what you can write in them, and how the system builds and rolls them.

## Where formulas go

| Where | Field | What it is |
| --- | --- | --- |
| Skill or spell | **Damage** | The damage at the current rank. |
| Skill or spell | The damage box on each **Rank upgrades** row (Rank 5, 10, 15) | Replaces **Damage** from that rank on. Leave blank to keep using **Damage**. |
| Skill or spell | **Healing**, and **From Rank 5 / 10 / 15** | Health slots restored, not hit points. |
| Weapon | **Damage** | Added on top of the weapon skill's damage (see [Weapons](#weapons)). |
| Consumable | **Damage** | A thrown or used item's own damage. |
| Attacks table row (the pen) | **Damage formula** | Replaces the row's damage entirely. Leave blank to use the weapon or skill damage. |
| Attacks table row (the pen) | **Damage Bonus** | Added to the row's damage. |
| Mob attack (the pen) | **Damage** | The mob's damage for that attack, often `1d8+F` style. (**Published to hit** takes `15+F` style values the same way.) |
| Effect | **Damage Bonus** rule element | Added to every attack it covers (see [Damage bonuses from effects](#damage-bonuses-from-effects)). |

## What you can write

### Dice and numbers

Anything Foundry's dice roller accepts works:

| Formula | Means |
| --- | --- |
| `1d8` | One eight-sided die. |
| `2d6+3` | Two d6 plus 3. |
| `1d8+1d4` | Two different dice added together. |
| `3*1d6` | One d6 multiplied by 3. |
| `2d20kh` | Roll two d20 and keep the highest. |
| `(1d6+2)*2` | Parentheses group parts. |

Spaces are ignored. Results are rounded down wherever the system divides damage.

### CrawlSpace words

| Word | Becomes | Example |
| --- | --- | --- |
| `RANK` | The skill's or spell's current rank (after effects). | `1d6+RANK` at Rank 7 is `1d6+7`. |
| `RANK_DIE` | The die for the current rank (table below). | `RANK_DIE+2` at Rank 8 is `1d8+2`. |
| `STR`, `INT`, `CON`, `DEX`, `CHA` | That stat's **modifier**. `STR MOD` works too. | `1d8+STR` with a STR modifier of 3 is `1d8+3`. |
| `F` | The current floor. Must be a capital F on its own. | `1d8+F` on Floor 4 is `1d8+4`. |

You can multiply the rank die: `2*RANK_DIE` rolls the rank die twice.

**Rank dice** (Core Rulebook p.176):

| Rank | `RANK_DIE` |
| --- | --- |
| 0 | 0 |
| 1 | 1 |
| 2–3 | 1d2 |
| 4–5 | 1d4 |
| 6–7 | 1d6 |
| 8–9 | 1d8 |
| 10–11 | 1d10 |
| 12–13 | 1d12 |
| 14–15 | 1d8+1d6 |
| 16–17 | 2d8 |
| 18–19 | 1d10+1d8 |
| 20 | 2d10 |

### Roll data

Formulas can also use Foundry's `@` roll data from the attacker:

| Key | Value |
| --- | --- |
| `@str`, `@int`, `@con`, `@dex`, `@cha` | The enhanced stat score. |
| `@strMod`, `@intMod`, … | The stat modifier (the same as writing `STR`). |
| `@floor` or `@F` | The current floor. |
| `@level` | The level. |
| `@evade`, `@dr` | Crawlers only: total Evade and DR. |

## How damage is built

### Skills and spells

The highest **Rank upgrades** damage the rank has reached is used (Rank 15, then 10, then 5); with none filled in, **Damage** is used. `RANK` and `RANK_DIE` are filled in for the current rank, so the sheet and the Attacks table show the formula you will actually roll.

### Weapons

A weapon's attack rolls **its skill's damage plus the weapon's own Damage**:

- A Handgun skill with `RANK_DIE` and a handgun with `1d4` rolls `RANK_DIE+1d4`.
- A weapon with no skill damage rolls only its own Damage.
- A row's **Damage formula** replaces all of it. Its **Damage Bonus** adds to whatever the row rolls.

### Damage bonuses from effects

A **Damage Bonus** rule element adds its formula to every attack it covers: weapon attacks, skill attacks, spells, or only attacks made with the skills, spells or weapons it names. It can add damage types and Armor Piercing.

- `RANK` and `RANK_DIE` in a bonus use the rank of the skill or spell that owns the effect, or else the attack's rank.
- A condition with stacks multiplies its bonus: 3 stacks of `+2` adds `3*(2)`.

### Damage effect skills

Skills marked as **damage effects** (Aiming, for example) show up as a tick box in the roll dialog of the attacks they modify. Ticked, they add their own damage, and their rank to hit if they are set to.

## Hit tiers

The attack card's damage buttons roll the same formula three ways:

| Button | Rolls |
| --- | --- |
| **Damage** | The formula as written. |
| **Amazing** | The formula plus the floor (`+F`). |
| **Critical** | Every die in the formula doubled (`2d6` becomes `4d6`). Flat numbers are not doubled. |

On a Critical, **rank dice and effect damage bonuses are not doubled**. They are added once. So `2d6+RANK_DIE` at Rank 8 rolls `4d6+1d8`, not `4d6+2d8`.

## Damage types

When an attack has more than one damage type, the total is split evenly between them, rounded down, and each share meets the target's resistances, vulnerabilities and immunities on its own. 10 damage that is Fire and Piercing is 5 Fire and 5 Piercing; a target resistant to Fire takes 2 + 5 = 7. See [Combat](Combat#what-happens-when-damage-is-applied) for the full order damage goes through.

## Healing

Healing formulas use the same words, but the result is **health slots**, not hit points. `1+RANK_DIE` heals 1 slot plus the rank die. **From Rank 5 / 10 / 15** healing replaces the base healing from those ranks, the same way damage does.

## Examples

| Formula | Rank 6, STR mod 2, Floor 3 | Critical |
| --- | --- | --- |
| `1d8+STR` | `1d8+2` | `2d8+2` |
| `RANK_DIE+RANK` | `1d6+6` | `1d6+6` (rank die added once) |
| `2d6+F` | `2d6+3` | `4d6+3` |
| `1d10+2*RANK_DIE` | `1d10+1d6+1d6` | `2d10+1d6+1d6` |
| `(1d4+STR)*2` | `(1d4+2)*2` | `(2d4+2)*2` |

## Checking a formula

- The Attacks table shows each row's damage with `RANK` and `RANK_DIE` already filled in. Hover the damage button to see its types.
- **Fill skill damage from compendium**, on the Skills tab, copies damage formulas onto skills and spells that are missing them.
- A formula Foundry can't read shows an error when you roll it. Check for missing `+` signs, lowercase `f` (the floor must be `F`), and unclosed parentheses.
