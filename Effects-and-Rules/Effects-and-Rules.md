Buffs, debuffs and item effects are Foundry **Active Effects** with a CrawlSpace effect sheet. You don't write change keys by hand. You add **rule elements** on the effect's **Rules** section, and the system stores each one as an Active Effect change.

This page covers the effect sheet, every rule element, triggers, durations, and conditions.

## The effect sheet

![An effect sheet with an Apply Condition rule](images/Effects-and-Rules/effect-sheet.png)

1. Kind
2. Applies
3. The rule's type
4. Condition
5. Applies to
6. When
7. Timing
8. Limit
9. Only attacks with

| Field | Meaning |
| --- | --- |
| On/off toggle (header) | Switches the effect on or off. |
| Kind | **Buff**, **Debuff**, or a plain **Effect**. |
| Stacks | How many stacks it has (at least 1). Stacks multiply Damage Bonus and Clean Up Damage. |
| Max stacks | The most stacks it can reach. Blank means no limit. A condition with Max stacks above 1 can be stacked. |
| Duration | Duration text, typed or picked with the clock. See [Durations](#durations). |
| Required Rank | On a skill or spell: the effect only works once that skill or spell reaches this Rank. |
| Until Rank | On a skill or spell: the effect stops working once that skill or spell reaches this Rank. Use it for a cost that a higher Rank takes away. With both, the effect works from the Required Rank up to the Rank below the Until Rank. |
| Cast at Rank | The Rank the spell was cast at. It is filled in when a spell is cast. |
| Applies | Only on an item's effect: **On self** (on the item's owner; **On self when cast** for a spell), **On target**, or **In area**. See [Where effects come from](#where-effects-come-from). An effect with triggered rules, such as one that applies a condition when you hit, needs **On self**. |
| Affects | Only for **In area**: who carries the effect while inside the placed area: **Friendly**, **Hostile (mobs)**, **Neutral** or **Everyone**. |
| Description | Free text. |
| Rules | The effect's rule elements. |

When an effect has shield slots left, the sheet shows how many remain.

## Where effects come from

**On an actor.** The effect applies while it is on and not expired.

**On an item, applying On self.** The effect applies to the item's owner, with some exceptions:

| Item | When the effect applies |
| --- | --- |
| Weapon, equipment, tattoo | Only while equipped. |
| Any item marked **Broken** | Never, until it is repaired. |
| Skill or spell with a **Required Rank** | Once the skill or spell reaches that Rank. |
| Skill or spell with an **Until Rank** | Until the skill or spell reaches that Rank. |
| Spell | Not all the time. When the spell is cast, a copy goes on the caster as a buff (or debuff, by its Kind). If the effect has no duration of its own, it uses the spell's Duration. Casting again replaces the copies from the last cast. The item's Effects tab labels these **On self when cast**. An effect flagged **Always on** (`flags.crawlspace.alwaysOn`) is the exception: it applies while the spell is known, like a skill's, so a trigger on it can wait for a kill. |

An actor can switch one of its items' effects off for itself from its Effects tab. The item keeps its own setting. The Effects tab shows why an effect isn't applying: *Expired*, *Broken*, *Not equipped*, *Rank too low*, *Rank too high* (past its Until Rank), *Off*, or *When cast*.

**On an item, applying On target.** The effect is a condition the item gives to targets. The tab labels it **On target**. Using the skill or spell posts a card that lists the conditions its current Rank gives. To apply one:

- click the crosshair on the card to apply it to your targeted tokens; or
- drag it from the card or the item sheet onto a token, or onto a sheet.

A player can apply it to a token they don't own: the active GM applies it for them. The condition's origin is the item, so effects that need to know the caster can find them.

**On an item, applying In area.** The effect goes on the item's placed area instead of on anyone. Pick in **Affects** who it works on, by each token's own disposition: **Friendly**, **Hostile (mobs)**, **Neutral** or **Everyone**. Tokens of that kind get it when they enter the area and lose it when they leave; ones already inside when it is placed get it straight away. It doesn't go on the item's card for targets. The area keeps a copy of the effect, so a used-up smoke bomb's cloud keeps working. Click the tag on the item's Effects tab to go round **On self → On target → In area**, or set **Applies** on the effect sheet. See [Areas and auras](Combat#areas-and-auras).

## How rules are stored

Each rule element is one Active Effect change: `{ "key", "type", "value", "phase": "initial" }`. **Edit as JSON** shows that JSON. You only need it for the [Custom](#custom) rule or to check a rule.

The examples on this page leave out `"phase": "initial"`. For `crawlspace.special` and `crawlspace.triggered` changes, they also show `value` unpacked as nested JSON so it is easier to read. In the stored change and in **Edit as JSON**, that `value` is one JSON string, with its quotes escaped:

```json
{
  "key": "lightOrb",
  "type": "crawlspace.special",
  "value": "{\"target\":\"20\",\"value\":\"30\",\"dimFeet\":\"40\"}",
  "phase": "initial"
}
```

There are three kinds of `type`:

- **Core `add` changes** on a system path, such as `system.dr.bonus`. Other modules and Foundry's own effect tools understand these.
- **`crawlspace.*` change types** for a named skill, spell, stat, health slot or roll. The name goes in `key`.
- **`crawlspace.special`** for everything else. `key` names the rule, and `value` is a JSON string of its fields.

A rule with a trigger is wrapped in a `crawlspace.triggered` change. See [Triggers](#triggers).

## Rule elements

On the effect's **Rules** section, pick a type from the **New Rule Element** list and click add. Each rule has its own fields. **Edit as JSON** opens the raw change. The trash can deletes the rule.

Some fields take a skill or spell. You can pick one from the list, type its name, or drop a skill or spell from a sheet or compendium. A linked name gets a button that opens the item. Damage type fields open a checklist.

Every rule also has a **When** field. It defaults to **Always (no trigger)**; see [Triggers](#triggers).

| Category | Rules |
| --- | --- |
| Stats | [Enhanced Stat Bonus](#enhanced-stat-bonus), [Base Stat Bonus](#base-stat-bonus), [Stat Modifier](#stat-modifier), [Stat Percent](#stat-percent), [Modifier Loss](#modifier-loss), [Evade](#evade), [Move](#move), [Step](#step) |
| Skills & spells | [Enhanced Skill Rank](#enhanced-skill-rank--enhanced-spell-rank), [Enhanced Spell Rank](#enhanced-skill-rank--enhanced-spell-rank), [Base Skill Rank](#base-skill-rank--base-spell-rank), [Base Spell Rank](#base-skill-rank--base-spell-rank), [Range](#range), [Rank Cap](#rank-cap), [Advantage / Disadvantage](#advantage--disadvantage), [Inherent Spell](#inherent-spell) |
| Attacks | [Damage Bonus](#damage-bonus), [Armor Piercing](#armor-piercing) |
| Damage response | [Damage Reduction](#damage-reduction), [Anti-Piercing](#anti-piercing) (not in the list; see its section), [Damage Type Resistance](#damage-type-resistance--vulnerability--immunity), [Damage Type Vulnerability](#damage-type-resistance--vulnerability--immunity), [Damage Type Immunity](#damage-type-resistance--vulnerability--immunity), [Condition Immunity](#condition-immunity), [Magic Damage Cap](#magic-damage-cap), [Half Area Damage](#half-area-damage) |
| Health | [Health Bonus](#health-bonus), [Shield](#shield), [Health Regeneration](#health-regeneration--mana-regeneration) |
| Mana | [Mana](#mana), [Mana Regeneration](#health-regeneration--mana-regeneration) |
| Special | [Apply Condition](#apply-condition), [Reduce Condition](#reduce-condition), [Note](#note), [Hotlist Slots](#hotlist-slots), [Extra Actions](#extra-actions), [Clean Up Damage](#clean-up-damage), [Light](#light), [Dark](#dark), [Raise as Minion](#raise-as-minion), [Custom](#custom) |

All results round down.

### Stats

#### Enhanced Stat Bonus

| Field | Meaning |
| --- | --- |
| Stat | STR, INT, CON, DEX or CHA. |
| Value | Added to the stat (negative to lower it). |

Adds to the stat's enhanced bonus, on top of its base value.

```json
{
  "key": "system.attributes.str.bonus",
  "type": "add",
  "value": 2
}
```

*A belt that gives +2 STR.*

#### Base Stat Bonus

| Field | Meaning |
| --- | --- |
| Stat | STR, INT, CON, DEX or CHA. |
| Value | Added to the stat's base value. |

Raises the base value itself. A Stat Percent rule works from the base value, so it counts this bonus.

```json
{
  "key": "system.attributes.con.value",
  "type": "add",
  "value": 1
}
```

#### Stat Modifier

| Field | Meaning |
| --- | --- |
| Stat | STR, INT, CON, DEX or CHA. |
| Value | Added to the stat's modifier, not the stat. |

```json
{
  "key": "system.attributes.dex.modBonus",
  "type": "add",
  "value": 1
}
```

#### Stat Percent

| Field | Meaning |
| --- | --- |
| Stat | STR, INT, CON, DEX or CHA. |
| Percent | A percentage of the stat's base value, added to the stat. |

`10` on a base STR of 25 adds 2 (10% of 25 is 2.5, rounded down).

```json
{
  "key": "str",
  "type": "crawlspace.statPercent",
  "value": 10
}
```

#### Modifier Loss

| Field | Meaning |
| --- | --- |
| Stat | The stat whose modifier becomes 0. |
| Lost for | **Everything**, **Attacks and Evade**, **Attacks**, **Evade**, or **Other checks**. |

The stat keeps its value. For the rolls it covers, its modifier counts as 0, whatever other rules add to it. Mobs don't roll, so a lost modifier comes off their numbers instead: their Evade and their attacks' to hit.

```json
{
  "key": "dex",
  "type": "crawlspace.modLoss",
  "value": true
}
```

```json
{
  "key": "dex",
  "type": "crawlspace.modLoss",
  "value": "attack,evade"
}
```

`true` is **Everything**. Otherwise the value lists the rolls, from `attack`, `evade` and `check`.

#### Evade

| Field | Meaning |
| --- | --- |
| Value | Added to Evade. |

```json
{
  "key": "system.evade.bonus",
  "type": "add",
  "value": 1
}
```

#### Move

| Field | Meaning |
| --- | --- |
| Value | Feet added to Move. |

A crawler's Move is 20 plus this bonus, halved by debuffs that halve Move.

```json
{
  "key": "system.move.bonus",
  "type": "add",
  "value": 10
}
```

#### Step

| Field | Meaning |
| --- | --- |
| Value | Feet added to Step. |

A crawler's Step is 10 plus this bonus.

```json
{
  "key": "system.step.bonus",
  "type": "add",
  "value": 5
}
```

### Skills & spells

#### Enhanced Skill Rank / Enhanced Spell Rank

| Field | Meaning |
| --- | --- |
| Skill (or Spell) | The skill's or spell's name. Separate several with commas. |
| Value | Ranks added. |

Added on top of the base Rank. The total can't go past the Rank cap (15, or 20 with a [Rank Cap](#rank-cap)).

```json
{
  "key": "Lockpicking",
  "type": "crawlspace.skillRank",
  "value": 2
}
```

```json
{
  "key": "Fireball, Frost Bolt",
  "type": "crawlspace.spellRank",
  "value": 1
}
```

#### Die Size

| Field | Meaning |
| --- | --- |
| Rolls | What it changes, separated by commas: **This item**, **Damage**, **Healing**, **Intervene**, **Call a Play**, **Help**, **All**, or a skill, spell or weapon by name. |
| Die size | Up or down 1 to 3 sizes, or set to a size. |

Dice move along d2, d4, d6, d8, d10, d12, d20 and stop at the ends. Every die in the roll changes. With several rules on one roll, the largest set size wins and then the steps add. **This item** changes only rolls made with the item the rule is on, such as one weapon's damage.

```json
{
  "key": "Call a Play",
  "type": "crawlspace.dieSize",
  "value": "d8"
}
```

```json
{
  "key": "This item",
  "type": "crawlspace.dieSize",
  "value": "+1"
}
```

#### Base Skill Rank / Base Spell Rank

| Field | Meaning |
| --- | --- |
| Skill (or Spell) | The skill's or spell's name. Separate several with commas. |
| Value | Ranks added to the base Rank. |

Base ranks count as the skill's own Rank, before enhanced bonuses. A race, class or background build uses these.

```json
{
  "key": "Swordsmanship",
  "type": "crawlspace.baseSkillRank",
  "value": 2
}
```

Skill and spell rank bonuses also count toward **Required Rank** and **Until Rank**, unless the rank bonus is itself on a rank-gated effect.

**Granted skills.** When an active, positive Enhanced or Base Skill Rank bonus names a skill a crawler doesn't have, the skill is added to the crawler: copied from the compendiums when one matches by name, or made with just its name. The added skill has a learned Rank of 0, so its ranks come only from the bonus. An item that grants a skill this way, such as a weapon with a skill rank effect, gives the skill when it is equipped. The skill stays if the bonus goes away; delete it by hand if you don't want it.

#### Range

| Field | Meaning |
| --- | --- |
| Skill or spell | A name, several separated by commas, or **All** for every skill and spell. |
| Range (ft) | Feet added to its range. A negative number shortens it, never below 0. |

Lengthens the range of the named skills and spells while the effect is active, on top of their range at the current Rank (see [Rank upgrades](Character-Sheet#skills-and-spells)). Only a range that starts with a distance grows: "60 ft" with +30 becomes "90 ft", while Touch, Self, Melee, Sight and area text such as "Self (30-foot cone)" stay as they are. Several Range rules add up.

The new range shows on the item, the crawler's spell table, the expanded rows and the Action HUD. A skill or spell that becomes ranged this way counts as ranged for [Reach and cover](Combat#reach-and-cover).

```json
{
  "key": "Fireball, Magic Missile",
  "type": "crawlspace.range",
  "value": 30
}
```

#### Rank Cap

| Field | Meaning |
| --- | --- |
| Skill or spell | A name, several separated by commas, or `*` for every skill and spell. |
| Rank cap | Only `20` has an effect. |

Lets the named skills and spells advance to Rank 20 instead of 15. It only works:

- on a race or class item, or on an ability whose category is racial or class; and
- once the character is on Floor 7 or deeper.

Gear and temporary buffs can't raise a cap. The plain Heal spell always stays at Rank 1.

```json
{
  "key": "rankCap",
  "type": "crawlspace.special",
  "value": {
    "target": "*",
    "value": "20"
  }
}
```

#### Advantage / Disadvantage

| Field | Meaning |
| --- | --- |
| Roll | **Attack rolls**, **Checks**, **Evade rolls**, or **Attacks against you**. |
| Applies to | `All`, or skill, spell or weapon names separated by commas. Attack rolls also match `Ranged` (ranged attacks) and `Spells` (magic attacks). |
| Mode | **Advantage** or **Disadvantage**. |

Advantage and Disadvantage cancel out, however many of each apply. **Attacks against you** applies to anyone attacking the effect's owner. When the owner rolls Evade instead (a crawler against a mob), it is flipped: attacks against you with Disadvantage give your Evade roll Advantage.

```json
{
  "key": "attackMode:Ranged",
  "type": "crawlspace.rollMode",
  "value": "advantage"
}
```

```json
{
  "key": "incomingAttackMode:All",
  "type": "crawlspace.rollMode",
  "value": "disadvantage"
}
```

The key is `<roll>:<applies to>`, where `<roll>` is `attackMode`, `checkMode`, `evadeMode` or `incomingAttackMode`.

#### Inherent Spell

| Field | Meaning |
| --- | --- |
| Spell | The spell's name. |
| Rank | The Rank it is cast at. |
| Cooldown | Duration text, such as `1 hour`. Blank uses the spell's own cooldown. |

Grants a spell the owner can cast without knowing it. It appears with the owner's inherent spells. It is looked up by name in the world, then in the compendiums, and cast as a temporary copy at the given Rank. It never costs mana. The cooldown starts after a successful cast.

```json
{
  "key": "inherentSpell",
  "type": "crawlspace.special",
  "value": {
    "target": "Magic Missile",
    "value": "3",
    "cooldown": "1 hour"
  }
}
```

### Attacks

#### Damage Bonus

| Field | Meaning |
| --- | --- |
| Applies to | Names of skills, spells or weapons, separated by commas. `Weapon` matches every weapon attack. |
| Formula | A damage formula. `RANK` and `RANK_DIE` use the Rank of the skill or spell the effect is on. On a cast buff, they use the Rank it was cast at. Otherwise they use the Rank of the attack. See [Damage Formulas](Damage-Formulas). |
| Damage types | The bonus damage's types. |
| Covers | **Named attacks only** (the names in Applies to), **Weapon attacks**, **Skill attacks**, **Spell attacks**, **Melee attacks**, **Ranged attacks** or **All attacks**. With Skill or Spell attacks and names in Applies to, only those names count. |
| Only when | **Always**, **Below full health** or **At half health or less**: the bonus counts only while the attacker's health is there. |
| Armor piercing | **Yes** makes covered attacks ignore DR. |

The formula is added to every attack it covers. Stacks multiply it: 3 stacks of `1d4` add `3*(1d4)`.

```json
{
  "key": "damageBonus",
  "type": "crawlspace.special",
  "value": {
    "target": "Weapon",
    "value": "1d6",
    "damageTypes": [
      "Fire"
    ],
    "damageScope": "weapon",
    "armorPiercing": false
  }
}
```

*A flaming oil: weapon attacks deal an extra 1d6 Fire damage.*

Damage Bonuses work on mobs as they do on crawlers: a mob's attacks are Weapon attacks (Melee or Ranged) unless they're magic, which count as Spell attacks, and each also goes by its own name.

#### Attack Bonus

Adds to the to-hit of the attacks it covers.

| Field | Meaning |
| --- | --- |
| Applies to | Names of skills, spells, weapons or mob attacks, separated by commas, or `All`. |
| Bonus | A number or formula, such as `2` or `RANK`. Stacks multiply it. |
| Covers | As for Damage Bonus. |
| Only when | As for Damage Bonus. |

On a crawler it shows as a modifier on the attack roll. On a mob it raises the attack's to-hit, the number crawlers Evade against (shown on the sheet's Attack button).

```json
{
  "key": "attackBonus",
  "type": "crawlspace.special",
  "value": {
    "target": "All",
    "value": "2",
    "damageScope": "all"
  }
}
```

*A war cry: every attack gets +2 to hit.*

#### Armor Piercing

No fields. Attacks made with the item this effect is on ignore DR. Put it on the weapon, skill or spell itself. On an actor's own effect it does nothing; use a Damage Bonus marked Armor piercing instead.

> **Armor Piercing works differently from the other rules.** Most rules change the actor. This one marks the *item*: it only affects attacks made with the weapon, skill or spell whose effect holds it. It doesn't matter what the effect does to the owner otherwise.
>
> A weapon attack counts both the weapon and the skill it uses. So the rule can go:
>
> - **on the weapon**: only that weapon's attacks pierce;
> - **on the skill** (such as a weapon skill): every attack made with that skill pierces, whatever the weapon.
>
> The effect holding it must still be active on the owner:
>
> - **Applies** is **On self** (the item's Effects tab says **On self**);
> - a weapon must be **equipped**, and not broken;
> - on a skill or spell, a **Required Rank** makes it a Rank upgrade.

**Example: a piercing spear.**

1. Open the spear's sheet and go to its **Effects** tab. Create an effect, such as *Piercing Tip*.
2. Leave **Applies** on **On self**.
3. On the effect's **Rules**, add **Armor Piercing**. It has no fields.
4. Equip the spear. Its attacks on the Attacks table now ignore DR.

```json
{
  "key": "armorPiercing",
  "type": "crawlspace.special",
  "value": {
    "target": "",
    "value": ""
  }
}
```

**Example: a skill that pierces from Rank 10.** On the skill's Effects tab, create an effect with **Required Rank** 10 and an **Armor Piercing** rule. Every attack made with the skill ignores DR once it reaches Rank 10.

**Other ways to pierce armor:**

| Where | Use it for |
| --- | --- |
| The **Armor piercing** box under an item's **Damage** | A weapon, skill or spell that always pierces. No effect needed. |
| The **Armor piercing** box on an Attacks table row (the pen) | One attack row only. |
| A [Damage Bonus](#damage-bonus) with **Armor piercing: Yes** | An effect on the actor that makes *other* attacks pierce, such as a buff on all weapon attacks or on named skills. |
| An Armor Piercing rule (this one) | Piercing that can be switched off, that needs the weapon equipped, or that comes with a Rank. |

The target's DR is skipped, unless it has [Anti-Piercing](#anti-piercing).

### Damage response

#### Damage Reduction

| Field | Meaning |
| --- | --- |
| Value | Added to DR. |

```json
{
  "key": "system.dr.bonus",
  "type": "add",
  "value": 2
}
```

#### Anti-Piercing

Armor Piercing attacks normally skip DR. **Anti-Piercing** lets some DR stop them anyway. Like Armor Piercing, it cares which item it is on:

| Effect is on | DR that still counts against piercing |
| --- | --- |
| A piece of armor or a shield (an equipment item) | That piece's DR, while it is equipped and not broken. A shield counts its DR left after failed Shield Blocks. |
| The actor itself (no item) | All the actor's DR. |
| Any other item (a tattoo, a skill…) | None. |

With several Anti-Piercing pieces, their DR adds up, but never past the actor's total DR. Damage that isn't Armor Piercing uses DR as usual.

**Adding it.** Anti-Piercing isn't in the **New Rule Element** list. Either:

- **Name the effect "Anti-Piercing".** A new effect with that name gets the rule automatically, on an item or an actor. The compendium's Anti-Piercing buff works this way. Renaming an existing effect doesn't add it.
- **Or add it with a [Custom](#custom) rule:** key `antiPiercing`, change type `crawlspace.special`, value `{"target":""}`.

Either way it shows on the Rules list as **Special (other)**.

**Example: anti-piercing plate.**

1. Open the armor's sheet and go to its **Effects** tab.
2. Create an effect named *Anti-Piercing*, and leave **Applies** on **On self**.
3. Equip the armor. Its DR now counts against Armor Piercing attacks. Other armor the wearer has doesn't.

```json
{
  "key": "antiPiercing",
  "type": "crawlspace.special",
  "value": {
    "target": ""
  }
}
```

#### Damage Type Resistance / Vulnerability / Immunity

| Field | Meaning |
| --- | --- |
| Damage type | A damage type, or `All`. |

Adds the type to the owner's resistances, vulnerabilities or immunities. Damage applies them automatically.

```json
{
  "key": "system.traits.resistances",
  "type": "add",
  "value": "Fire"
}
```

The other keys are `system.traits.vulnerabilities` and `system.traits.immunities`.

#### Condition Immunity

| Field | Meaning |
| --- | --- |
| Debuff | A standard debuff's name. |

The owner can't get that debuff. If they already have it, or a condition with the same name, it is removed and the System AI posts about it in chat.

```json
{
  "key": "system.traits.conditionImmunities",
  "type": "add",
  "value": "Poisoned"
}
```

#### Magic Damage Cap

| Field | Meaning |
| --- | --- |
| From | **Skills and spells**, **Skills**, or **Spells**. |

Magic damage from that kind of source is capped at what the attack would deal at its first tier: one die per dice group, so `3d8+5` is capped at a `1d8+5` roll.

```json
{
  "key": "magicDamageCap",
  "type": "crawlspace.special",
  "value": {
    "target": "Spells",
    "value": ""
  }
}
```

#### Half Area Damage

No fields. Damage from area attacks is halved before anything else applies.

```json
{
  "key": "areaDamageHalf",
  "type": "crawlspace.special",
  "value": {
    "target": "",
    "value": ""
  }
}
```

#### No Extra Damage on Failed Evades

No fields. A Major or Critical Fail on an Evade costs the owner no extra damage. The injury after combat still applies. See [Evade results](Combat#evade-results).

```json
{
  "key": "evadeFailGuard",
  "type": "crawlspace.special",
  "value": {
    "target": "",
    "value": ""
  }
}
```

#### Health Slot Cap

A single hit takes no more than this many health slots, whatever its damage.

| Field | Meaning |
| --- | --- |
| Max slots | The most slots one hit can take. |
| Hits from | **Melee attacks**, **Ranged attacks** or **All attacks**. |
| Unless | **Amazing Success or better**, **Critical Success** or **Never**: hits at that result get through the cap. |

The damage card says when the cap held: *at most 1 slot from this hit*.

```json
{
  "key": "slotCap",
  "type": "crawlspace.special",
  "value": {
    "target": "",
    "value": "1",
    "scope": "melee",
    "unless": "amazing"
  }
}
```

#### Mob abilities that work by themselves

Some mob abilities need no effect: a mob whose stat block lists the ability by name gets its rules automatically. The Goblin's **Spunk** is one: a Health Slot Cap of 1 against melee hits (unless Amazing or better) and a +1 Damage Bonus to all its attacks while below full health. Give any other creature the same behavior with an effect holding those rules.

### Health

#### Health Bonus

| Field | Meaning |
| --- | --- |
| Slots | The health slots it adds to, separated by commas, from `1` to `10`. |
| Value | Added to each named slot's health: a number, or a formula with `F` for the floor, such as `F` or `F+1`. |

Each health slot's health is the CON modifier plus its bonuses.

```json
{
  "key": "1,2,3",
  "type": "crawlspace.healthBonus",
  "value": 2
}
```

#### Shield

| Field | Meaning |
| --- | --- |
| Slots | How many shield slots it starts with. A number, or a stat code such as `CON` for that stat's modifier. |
| Damage per slot | How much damage one slot absorbs. A number or a stat code. |
| Blocks | **All damage**, or **Non-magic damage only**. |

Temporary shield slots on a condition. Each slot absorbs up to its damage per slot. When the last slot is used, the condition ends. The effect sheet shows the slots left.

```json
{
  "key": "shield",
  "type": "crawlspace.special",
  "value": {
    "target": "10",
    "value": "CON",
    "scope": "all"
  }
}
```

In the JSON, `target` is the damage per slot and `value` is the slot count.

#### Health Regeneration / Mana Regeneration

| Field | Meaning |
| --- | --- |
| Amount | For health: health slots, or a percentage of all 10 slots (`20%`). For mana: a number, a stat code (that stat's modifier), or a percentage of max mana. |
| Every | How often, as duration text: `1 round`, `10 minutes`. Blank means every round. |
| Faster every | A shorter interval, used once the Rank reaches the stat below. |
| Faster once Rank reaches | A stat. Once the Rank of the skill or spell this effect is on reaches that stat's modifier, it uses **Faster every**. |

Regeneration counts game time, so it keeps running outside combat and during rests. A timed effect only regenerates while it lasts.

```json
{
  "key": "manaPerRound",
  "type": "crawlspace.special",
  "value": {
    "target": "",
    "value": "INT",
    "interval": "1 minute",
    "fastInterval": "1 round",
    "fastStat": "INT"
  }
}
```

```json
{
  "key": "regenPerRound",
  "type": "crawlspace.special",
  "value": {
    "target": "",
    "value": "1",
    "interval": "10 minutes",
    "fastInterval": "",
    "fastStat": ""
  }
}
```

### Mana

#### Mana

| Field | Meaning |
| --- | --- |
| Value | Added to max mana. |

```json
{
  "key": "system.mana.bonus",
  "type": "add",
  "value": 5
}
```

Mana Regeneration is under [Health Regeneration / Mana Regeneration](#health-regeneration--mana-regeneration).

### Special

#### Apply Condition

| Field | Meaning |
| --- | --- |
| Condition | A standard debuff's name, or a condition dropped onto the field (stored by its UUID). |
| Stacks | How many stacks to apply (at least 1). |
| Applies to | **Yourself**, or **The other side** (your target, or the one attacking you). |
| Stack up to | Blank: a new copy each time the trigger fires. A number, or `RANK` for the item's Rank: firing again adds a stack to the copy it gave before, up to that many, and restarts its duration. |

Always triggered. It has no **Always** option, and a new one starts on **Amazing Success**. Immunities still apply.

> **Put this rule on an effect that applies to you, even when the condition is for your target.**
>
> A trigger only fires from effects that are active on the one rolling, or the one being attacked. The effect holding this rule works for its *owner*: it watches the owner's rolls. **Applies to** on the rule decides who gets the condition.
>
> So for "when I hit something, it becomes Burned":
>
> 1. On the item, the effect's **Applies** is **On self**, as the item's Effects tab labels it.
> 2. The rule's **When** is the hit you want, such as **Any success** or **Critical Success**.
> 3. The rule's **Applies to** is **The other side**.
>
> On a weapon, the effect must also be equipped to work. If **Applies** is **On target**, the effect is a condition for targets: it never sits on the attacker, so its trigger never fires.
>
> On a spell, the item's Effects tab labels it **On self when cast**: casting the spell puts the effect on the caster. That copy belongs to the caster, not the spell, so its trigger fires for any of the caster's rolls while it lasts.

```json
{
  "key": "applyCondition",
  "type": "crawlspace.triggered",
  "value": {
    "when": "rollCritSuccess",
    "timing": "after",
    "change": {
      "key": "applyCondition",
      "type": "crawlspace.special",
      "value": {
        "condition": "Burned",
        "stacks": 1,
        "target": "other"
      }
    }
  }
}
```

*A fire sword: a Critical Success sets the target on fire once the damage lands.*

#### Reduce Condition

The opposite of Apply Condition. Use it for cures such as an Antidote.

| Field | Meaning |
| --- | --- |
| Condition | A standard debuff's name, a condition's name, or a condition dropped onto the field. |
| Stacks (0 = all) | How many stacks to take off. Taking off the last stack removes the condition. **0** removes it outright, whatever its stacks. |
| Applies to | **Yourself**, or **The other side**. |

It has two uses:

- **With a trigger**, it works like Apply Condition: it takes the condition off you or the other side when the trigger fires.
- **With When set to Always**, it works when the effect is given: when a consumable holding it is used (whether or not its effect is **On self**), or when a skill or spell's condition holding it is applied to a target from its card. **Yourself** is the one who gets the effect, and **The other side** is the one it came from. An effect that only reduces conditions isn't left on the target.

For an Antidote: on a consumable, add an effect, then add a Reduce Condition rule to it, with Condition **Poisoned**, Stacks **1** and When **Always**. Using the Antidote takes one stack of Poisoned off its user.

#### Note

| Field | Meaning |
| --- | --- |
| Text | Shown in chat when the trigger fires. |

Always triggered; a new one starts on **You are critically hit**. The text is added to the roll's chat card under the effect's name, or posted as a new message when there is no card.

```json
{
  "key": "note",
  "type": "crawlspace.triggered",
  "value": {
    "when": "hitCrit",
    "timing": "before",
    "change": {
      "key": "note",
      "type": "crawlspace.special",
      "value": {
        "text": "The amulet cracks. Roll on the curse table."
      }
    }
  }
}
```

#### Hotlist Slots

| Field | Meaning |
| --- | --- |
| Value | Added to hotlist capacity (10 by default). |

```json
{
  "key": "system.hotlist.bonus",
  "type": "add",
  "value": 2
}
```

#### Extra Actions

| Field | Meaning |
| --- | --- |
| Value | Actions added each round, on top of the usual 2 (up to 20 extra). |

```json
{
  "key": "system.actions.extra",
  "type": "add",
  "value": 1
}
```

#### Clean Up Damage

| Field | Meaning |
| --- | --- |
| Formula | A damage formula. `F` is the actor's floor. |
| Damage types | The damage's types. |

Rolled against the condition's owner at each round's Clean Up, times its stacks. Standard debuffs that deal damage have this built in. A condition's own Clean Up Damage rule replaces the debuff's.

```json
{
  "key": "cleanup",
  "type": "crawlspace.special",
  "value": {
    "value": "1d6+F",
    "damageTypes": [
      "Acid"
    ]
  }
}
```

#### Light

| Field | Meaning |
| --- | --- |
| Bright (ft) | Bright light radius. |
| Dim (ft) | Dim light radius. It is never less than Bright. |
| Range (ft) | Only for a light orb you can move, like Torch's: how far it can be moved from its caster (see [Character Sheet](Character-Sheet#spells-with-their-own-tools)). It doesn't change the light; Bright and Dim do. Leave it at 0 for anything else. |

While the actor has this effect, its tokens glow with that light. The token's own light comes back when the effect ends. With several lights, the brightest one wins. On gear, such as a lantern, the light is on while the item is equipped and goes off when it is unequipped, broken, removed, or switched off on the actor's Effects tab.

Give the gear's effect a **Duration** (such as "1 hour") to make it a **torch**: it starts unlit, even when equipped, and burns only while it is lit. Light it, or put it out, with the torch button on the token HUD or the switch on the actor's Effects tab. Its time counts down on the game clock, not in real time: the GM's **Time** controls, upkeep and rests, and combat rounds (10 seconds each) all move it on. A torch put out or unequipped keeps the time it has left. When the time runs out, the light goes out and one torch of the stack is used up (a stack of 5 drops to 4, unlit); the last one is removed. See [Character Sheet](Character-Sheet#torches-and-lanterns).

```json
{
  "key": "lightOrb",
  "type": "crawlspace.special",
  "value": {
    "target": "20",
    "value": "30",
    "dimFeet": "40"
  }
}
```

#### Dark

| Field | Meaning |
| --- | --- |
| Dark (ft) | Darkness radius. |
| Dim (ft) | Dim radius. It is never less than Dark. |
| Range (ft) | As for [Light](#light): only for an orb you can move. |

The same as [Light](#light), but the token gives off darkness (Foundry's negative light) instead, which dims or blacks out the light around it. If an actor has both a Light and a Dark rule, the Dark one wins. It ends the same ways a light does, and the token's own light comes back.

#### Raise as Minion

No fields. Put it on a condition with **Applies** set to **On target**, and apply that condition to a mob, usually a dead one. The mob:

- rises at half its health slots;
- becomes its caster's minion and fights on the crawlers' side;
- can be moved and rolled for by the caster's players, but not edited.

When it dies again, or the condition ends, it goes back to being the dead mob it was.

```json
{
  "key": "raiseMinion",
  "type": "crawlspace.special",
  "value": {
    "target": "",
    "value": ""
  }
}
```

#### Copies of a pet or minion

One field: **Copies**, how many copies to make. Put it on a spell's effect that is cast on a pet or minion, as Clockwork Triplicate does. When it lands, the follower's token splits into that many extra copies for the spell's duration. Each copy needs its own command. A copy that runs out of Health explodes, and every copy explodes when the spell ends. See [Clockwork Triplicate](Pets-Mounts-and-Minions#clockwork-triplicate).

#### Roll Check for a Reward

A check that pays out when it goes well, such as a race that rolls Performance after a kill to gain Popularity. It always has a trigger, **You kill a foe** by default.

| Field | Meaning |
| --- | --- |
| Skill | The skill or stat to roll. |
| On this result or better | **Success**, **Amazing Success** (the default) or **Critical Success**. |
| Reward | **Popularity**, **Gold**, **AI Favor**, **Mana**, or **Heal Health Bar slots**. |
| Amount | How much. It can be a formula. |

When the trigger fires, the check is rolled for the owner and posted to chat. On the result or better, the reward is given, with a line in chat ("+1 Popularity").

#### Reward

The same reward with no check: **Popularity**, **Gold**, **AI Favor**, **Mana** or **Heal Health Bar slots**, and an **Amount**. Mana goes up to max mana only, and mana already above max (a temporary boost) is left as it is. It always has a trigger, **You kill a foe** by default. Use a [limit](#limits-and-filters) to keep it to once per round, combat, day or floor.

It can also be a cost: **Lose Health Bar slots** takes that many whole slots from the owner, past DR and shields. It posts the usual health card with an **Undo** button instead of a reward line. With the timing **After it resolves (damage applied)**, it happens when the hit's damage is applied, so the damage card's **Undo** gives the slots back too.

**Example: Noggin Nocker.** A successful Noggin Nocker attack costs its user 1 Health Bar slot until the skill reaches Rank 5. The skill in the content compendium has an effect for this, *Noggin Nocker: Health Bar slot cost*. It has **Until Rank** 5 and a **Reward** rule: **Lose Health Bar slots**, Amount 1, trigger **Any success**, timing **After it resolves**. The rule is on the skill, so it only fires for Noggin Nocker attacks. Crawlers that already had the skill before this need it again from the compendium.

#### Adopt a race or class

Lets the item's owner take on another race's or class's abilities for a while: a shapeshifter that becomes races it has touched, or an actor who borrows a new class each floor. The owner picks and ends forms in the **Forms** section of the Abilities tab (see [Character Sheet](Character-Sheet#forms)).

| Setting | Choices |
| --- | --- |
| Race or class | Which one the rule adopts. |
| Choices come from | The owner's **library** of learned forms, a **random** few (with how many to offer), or **any**. "Any" can also open up from a Rank of the item. |
| Stat bonuses, Skills | Come along **always**, **never**, or **on a roll**. |
| Benefits and detriments | **All**, **none**, or **each on a roll**. |
| The roll | The die rolled for each part on a roll, and the result it needs (for example `1d2`, needing 2). |
| Lasts | Until the owner changes back, or until they reach another floor (then they are asked for a new choice). |
| Keep ranked skills | From this Rank, skills the form gave that were ranked up stay when the form ends. 0: never. |

Learning a form: target a token and use **Learn from targeted tokens**, or add one by name. When the token's actor has no race, the GM is asked to give it one (see [GM Guide](GM-Guide#mobs-bosses-and-npcs)).

#### Custom

| Field | Meaning |
| --- | --- |
| Key | The change key: a system path such as `system.dr.bonus`, or a name for a `crawlspace.*` type. |
| Change type | Any registered change type: one of Foundry's own, such as `add`, `multiply` or `override`, or a `crawlspace.*` type. |
| Value | The change's value. |

For anything the other rules don't cover.

```json
{
  "key": "system.evade.bonus",
  "type": "override",
  "value": "0"
}
```

#### Special (other)

Older data may have a `crawlspace.special` change with a key that has no rule of its own. It shows as **Special (other)** with **Special**, **Applies to** and **Value** fields. It isn't offered for new rules.

## Triggers

A rule's **When** field makes it wait for an event instead of always applying.

| Group | Trigger | `when` id | Fires when |
| --- | --- | --- | --- |
| Your roll | Critical Success | `rollCritSuccess` | Your check or attack is a Critical Success. |
| | Amazing Success | `rollAmazing` | Your roll is an Amazing Success. |
| | Success | `rollSuccess` | Your roll is a plain Success. |
| | Any success | `rollAnySuccess` | Any of the three above. |
| | Fail | `rollFail` | Your roll is a plain Fail. |
| | Major Fail | `rollMajorFail` | Your roll is a Major Fail. |
| | Critical Fail | `rollCritFail` | Your roll is a Critical Fail. |
| | Any fail | `rollAnyFail` | Any of the three above. |
| An attack against you | You are targeted | `targeted` | You are a target of an attack, whatever the result. |
| | You are hit (any) | `hitAny` | Any hit on you. |
| | You are hit | `hit` | A normal hit. |
| | You are amazingly hit | `hitAmazing` | An Amazing hit. |
| | You are critically hit | `hitCrit` | A Critical hit. |
| | It misses you (any) | `missAny` | Any miss. |
| | It misses you | `miss` | A normal miss. |
| | It majorly misses you | `missMajor` | A Major miss. |
| | It critically misses you | `missCrit` | A Critical miss. |
| Other | You take health slot damage | `damaged` | You lose at least one health slot. |
| | You are healed | `healed` | You get back health. |
| | You start Dying | `dying` | You become Dying. |
| | Each Clean Up | `cleanUp` | Each round's Clean Up, while you are in the combat. |
| | On use | `onUse` | You use the item the rule is on: its Use button, a consumable, or one of its on-use abilities. A rule on the actor fires for any item used. |
| | You kill a foe | `kill` | One of your attacks or spells drops a creature to 0. |
| | A foe you marked dies | `markedDies` | A creature carrying a condition from the item this rule is on (a spell's mark) drops to 0, whoever dealt the damage. Only that item's rules fire. |
| | A foe you marked survives | `markedSurvives` | That condition ends on schedule (its duration, such as *Until the start of your next Crawler Action Phase*) with the creature still above 0. |

An attack fires the triggers once per target: the attacker's roll triggers and each target's defense triggers.

**Rules on items that roll.** On a weapon, skill, spell or consumable, the "Your roll" triggers only fire for rolls made with that item. A sword's "Amazing Success" is about the sword's attacks, not every check its wielder makes. Rules on other items and on the actor fire for any roll.

### Timing

A triggered rule also has a **Timing** field:

| Timing | Fires |
| --- | --- |
| **Before it resolves (at the roll)** | When the attack or check card is posted. |
| **After it resolves (damage applied)** | When the hit's damage is applied. |

Timing only matters for an attack that hits, which has two moments: the roll and the damage. A miss, a check, and the "Other" triggers have one moment, so both timings fire then.

### Limits and filters

A triggered rule has three more fields:

| Field | Meaning |
| --- | --- |
| **Limit** | **No limit**, **Once per round**, **Once per combat**, **Once per day** or **Once per floor**. A day follows the game clock. |
| **Uses per limit** | How many times it can fire within that limit (1 by default). |
| **Only attacks with** | The rule fires only for attacks made with these names, separated by commas: an item, a skill or a spell by name, or `Weapon`, `Melee`, `Ranged` or `Unarmed`. For example, *after you kill an enemy with a melee weapon* is the **You kill a foe** trigger with `Melee`. |
| **Only against** | **Anyone**, **A foe of at least half your level** (rounded down) or **A foe of at least your level**. |

In the stored form these are `limit`, `uses`, `with` and `foe` (`halfLevel` or `level`), beside `when` and `timing`. Apply Condition's **Stack up to** is `upTo`.

For example, the Game Content module's Soul Collector has an effect for each Rank tier: **You kill a foe**, only attacks with Soul Collector, only against a foe of at least half your level, applying the spell's own damage bonus condition stacked up to `RANK`. Each tier's condition has its own duration, and a higher tier takes over the stacks a lower one gave.

### What a trigger does

| Rule | When it fires |
| --- | --- |
| Apply Condition | Puts the condition on yourself, or on the other side: your target, or the one attacking you. The effect holding the rule must still apply to you (see [Apply Condition](#apply-condition)). |
| Reduce Condition | Takes stacks of the condition off you or the other side (see [Reduce Condition](#reduce-condition)). |
| Roll Check for a Reward, Reward | Rolls the check, or gives the reward (see [Roll Check for a Reward](#roll-check-for-a-reward)). |
| Note | Adds its text to the chat card. |
| Any other rule | Gives you a buff named after the source, holding that one rule. It uses the source effect's Duration text, so give the source effect a duration. Firing again refreshes it. |

For example, an Evade +2 rule on **You are hit (any)** gives a short Evade buff after each hit.

**Triggered rules belong on effects that apply to their owner.** A trigger is the owner's: their roll, or an attack on them. Only effects active on that actor are checked, so an item's effect needs **Applies to the owner** on (and a weapon, equipment or tattoo must be equipped). An effect with it off is a condition for targets, and its triggers never fire for the item's owner. To affect someone else, use [Apply Condition](#apply-condition) with **Applies to: The other side**.

Triggers are carried out by the active GM, so a GM must be logged in. Players' clients send them to the GM.

### Stored form

A triggered rule is one change of type `crawlspace.triggered`. Its value holds the trigger, the timing and the rule's own change:

```json
{
  "key": "system.evade.bonus",
  "type": "crawlspace.triggered",
  "value": {
    "when": "hitAny",
    "timing": "after",
    "change": {
      "key": "system.evade.bonus",
      "type": "add",
      "value": 2
    }
  }
}
```

## Durations

Type a duration, or pick one with the clock. Foundry tracks it on the game clock.

**Times.** Numbers with units: `30 seconds`, `5 minutes`, `2 days 3 hours`, `3 rounds`. A round is 10 seconds, and a dungeon day is 30 hours. `next round` is one round.

**Events.** These end the condition when something happens. A text can name more than one: *Until the end of the next round, or you take at least 1 HP slot damage* ends on either.

| Duration text | Ends when |
| --- | --- |
| Until the end of combat | The combat ends. |
| Until you are healed at least 1 health slot | You are healed. |
| Until you take at least 1 HP slot of damage | You lose a health slot. |
| Ends once you make a check | You make a check (a mob: it declares an attack). |
| Until the end of the next action you take | You make your next roll (a mob: it declares an attack). |
| Until you die | You are marked defeated. |
| Until the end of a short rest | A short, long or full rest ends. |
| Until you complete a long rest | A long or full rest ends. |
| Until you finish a full day of rest | A full rest ends. |
| Until you enter a saferoom | You enter a safe room. |
| Until you leave this floor | You leave the floor. |
| Until the start of your next Crawler Action Phase | The combat moves on into the next Crawler Action Phase, or combat ends. |
| Until cured with a bandage | Not on its own: an item or effect that reduces the condition (a bandage) removes it, or remove it by hand. |
| While the source is active | Never on its own: remove it by hand. |

Other text, such as *until treated with an antidote*, is kept and doesn't end on a timer. An item or effect with a [Reduce Condition](#reduce-condition) rule removes the condition when it's used (an Antidote that reduces Poisoned), or remove it by hand.

**Per Rank.** `1 minute per Rank` (or `/ Rank`, `x Rank`) is multiplied by the Rank the spell or skill was cast at: at Rank 6 it lasts 6 minutes. Without a Rank, it stays for the GM to end.

## Conditions and stacks

Debuffs replace Foundry's core status effects. There are 27 standard debuffs, available on the token HUD, the sheet's **Add debuff** button, and the **Apply Condition** rule. A standard debuff can:

- stack, if it is stackable;
- deal Clean Up damage each round, times its stacks;
- give a penalty to checks, times its stacks;
- give Disadvantage on checks or attacks;
- halve Move.

A creature immune to a debuff never gets it (see [Condition Immunity](#condition-immunity)).

On the canvas, a token's effects show as round badges on an arc around it, with a second ring when the first is full. A stacked condition shows its stack count at its badge's lower right. Gear set bonuses show no badge.

### Rules built into the standard debuffs

Some standard debuffs carry rule elements of their own. They are added when the debuff lands, however it got there: the token HUD, a compendium, an import, or an older condition already in the world (the GM's client fills those in on load).

| Debuff | Rules it carries |
| --- | --- |
| Held, Take Down | Attacks against the creature have Advantage. |
| Queasy, Stunned | Disadvantage on attack rolls and checks. |
| Shit-Faced | Disadvantage on attack rolls, checks and Evade. |
| Staggered, Terrified | Disadvantage on attack rolls. |
| Woozy | Modifier Loss: DEX, for attacks and Evade. |

Mobs don't roll, so a mob's conditions that end on its next check or next action end when it declares an attack.

### Standard buffs

The standard buffs sit beside the debuffs on the token HUD's status list and in the Game Content **Buffs & Conditions** compendium. Each is **Internal** (always working) or **External** (it fires when something triggers it, and the player chooses whether to use it). More than three External Buffs at once breaks the **Rule of Three**, and the system warns.

- **Damage Reflection** asks on a card, after the crawler loses slots to an attacker, whether to make the attacker lose 1 slot. It needs as many slots as it has stacks.
- **Resistances & Immunities** asks for the damage types it covers and renames itself to match, such as *Resistance (Fire)*.
- **Sticky Feet** lasts DEX minutes.
- **Safe Fall** prevents falling damage.

### Rules built into compendium buffs

Some named buffs from the compendiums get rules that do what they describe. They are matched by name, including Rank versions such as *Astral Paw (Rank 5)*.

| Buff | What it does |
| --- | --- |
| Nitrous Oxide, Twinkle Toes | Double Move. |
| Anti-Piercing | The DR of the armor or shield it is on still counts against Armor Piercing damage. See [Anti-Piercing](#anti-piercing). |
| Astral Paw (Rank 5, Rank 15) | A Damage Bonus of `RANK_DIE` on Pugilism and Slice attacks, at the Rank it was cast at. |
| Good Sleep | Adds the actor's floor to every stat. |
| Iron Skin Potion | Doubles DR. |
| Invisible | Advantage on its attacks, Disadvantage on attacks against it. |
| Replenish Buff | Mana Regeneration: the INT modifier every 10 minutes. |
| You are full! | Health Regeneration: 2 slots every hour. |
| Water Breathing (Rank 10, Rank 15) | Advantage on Swimming checks. |
| Recovery, Restore | Act once when they land: Recovery fills Health, Restore fills Mana. Then they are removed. |

Conditions use the same clicks everywhere they show as icons (token HUD, sheets, party frames):

| Click | Does |
| --- | --- |
| Left click | Applies it, or adds a stack. |
| Right click | Takes off a stack, and removes it at the last stack. |
| Shift-click | Removes it outright. |

## Cooldowns

A skill or spell's **Cooldown**, and an [Inherent Spell](#inherent-spell)'s cooldown, start after a successful use. While one runs, the item can't be used again, and a warning says how long is left. Cooldowns are effects on the actor with no token icon. They expire on the game clock, or on an event such as a long rest.

A [damage effect skill](Damage-Formulas#damage-effect-skills)'s cooldown starts when an attack is made with it ticked. While it runs, its box in the roll dialog is greyed out with the time left.

### Cooldowns that change with Rank

Each **Rank upgrades** row (Rank 5, 10, 15) on a skill or spell has a **Cooldown** box. Filled in, it replaces the cooldown from that Rank on; blank keeps the one before. For example, **Cooldown** `24 hours` with `12 hours` at Rank 5 and `3 hours` at Rank 15 gives 24 hours at Ranks 1-4, 12 hours at Ranks 5-14 and 3 hours from Rank 15.

The sheet's summary, the item's row and the cooldown that starts all use the cooldown at the current Rank.

### Seeing a cooldown

While a cooldown runs, the item's icon on the hotbar and in the sheet's Skills, Spells and inventory tables is darkened, with a lit wedge sweeping clockwise from the top as the time runs out. A cooldown that waits on an event, such as a long rest, stays fully dark. Hover the icon, or the hourglass beside the item's name, for the time left, such as *1m 30s* or *2h 5m*: units that are zero are left out. Owners can reset a cooldown with the arrow beside the hourglass.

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

### Benefits with rules, and choices

A race's or class's benefits can carry rules of their own, so they work at the table instead of being only text:

- **Benefit effects.** An effect on the race or class can belong to one of its benefits. When the race or class is applied, the effect moves onto that benefit's ability, with its rules (for example a Kill trigger that heals, or a Damage Bonus for melee attacks).
- **"Of your choice" benefits.** A rule can name `{choice}` where a skill, spell or stat goes: "+2 in a Weapon Skill of your choice", "+2 to a stat of your choice". The crawler is asked when the race or class is applied, and the pick fills `{choice}`.
- **Pick one.** Benefits that share a **Pick one** label form a group, such as a race's subraces. The crawler picks one; only that benefit becomes an ability, with its rules and spells. A member's own choices are asked only once it is picked.
- **Choices for the whole race or class**, such as a passive spell to learn, with filters (a skill choice can be limited to skills of one stat).

Races and classes with rules can be written as JSON and brought in with **Import homebrew** (see [Importing from CrawlSpace](Importing-from-CrawlSpace#importing-homebrew)).
