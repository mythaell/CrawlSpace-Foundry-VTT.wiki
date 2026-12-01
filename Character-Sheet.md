
The crawler sheet has a sidebar, which is always visible, and icon tabs. Hover an icon to see its name.

## Sidebar

- **Stats:** each stat shows its unenhanced score, its enhanced score after effects, and its modifier. Click one to roll a check. Overrides live under **Calculations and overrides**.
- **Health bar:**
  - Crawlers have 10 health slots.
  - The number on a slot is the damage it takes to lose that slot: the CON modifier plus bonuses.
  - Click a slot to set health there.
  - At 0 the crawler is **Dying**.
- **Shield slots:**
  - Shield effects add slots. Each slot blocks a fixed amount of damage.
  - Click a slot to spend it.
  - Some shields block only non-magic damage.
- **Mana:** current mana over max mana. Max mana is enhanced Intelligence plus buffs.
- **Defenses:**
  - **Evade.**
  - **DR:** armor DR plus DR buffs.
  - **Shield DR:** from your equipped shield.
  - **Move** and **Step.**
  - **Actions per round:** 2, plus Extra Actions effects.
- **Immunities, vulnerabilities and resistances**, gathered from all your effects.
- The **Upkeep** button (see [Player Guide](Player-Guide#upkeep)).
- The **Kills** button: counts the crawler's kills by kind, from floor bosses down to crawlers, with − and + buttons. They show as skulls and stars on the crawler frame (see [GM Guide](GM-Guide#skulls-and-stars)).

## Skills and Spells

- **Ranks.** Each row shows a base rank and the rank after effects (the arrow). The base rank includes ranks your race and class give; typing a new base rank keeps those added on top. The enhanced rank is what you roll.
- **Rank 0.** A skill at Rank 0 (no enhanced ranks either) rolls at Disadvantage. Any use of it, success or failure, marks it for advancement. The usual upkeep rules apply: you choose one untrained skill to learn, and the others are removed.
- **Rank cap.** Ranks stop at 15. A race or class exception lifts linked skills to 20 from Floor 7.
- **Marked for advancement.** A successful use marks a skill or spell. Marked rows roll to advance during upkeep.
- **Rank upgrades.** Rank 5, 10 and 15 upgrades are listed on the item. An effect with a rank requirement switches on when that rank is reached.
- **Cooldowns.** These start only after the skill or spell is actually used, or, for a damage effect skill, when an attack is made with it ticked. A cooldown can get shorter at Rank 5, 10 and 15. Active cooldowns show on the Actions tab, where they can be reset.
- **Spells** cost mana:
  - Muted crawlers can't cast.
  - A spell you can't afford warns instead of casting.
  - Scrolls and tomes cast without being learned.
- **Inherent spells** are granted by an effect or by setting a spell's usage to **Inherent**. They cast without mana and show which item grants them.
- **Damage effect skills** change attacks made with other skills. They appear as a tick-box option in that attack's roll dialog. They add their damage (and optionally their rank to hit), or multiply the attack's base dice or its total. One with a condition, such as the target's health being low enough, ticks itself when the condition is met and can't be ticked when it isn't. See [Damage effect skills](Damage-Formulas#damage-effect-skills).
- **Fill skill damage from compendium** copies damage formulas onto skills and spells that are missing them.

### Damage and healing formulas

Formulas use Foundry dice notation plus a few CrawlSpace terms:

- `RANK`: the current rank.
- `RANK_DIE`: the die for the current rank (Core Rulebook p.176).
- Stat names.

A healing formula is in health slots.

See [[Damage Formulas]] for every word you can use, how weapon and skill damage combine, and how critical hits double dice.

When an attack does several damage types, the damage is split evenly between them, rounded down. Each part meets the target's resistances on its own.

## Attacks

The Attacks table is built from:

- your weapons, using the skill each weapon names;
- unarmed skills (Pugilism, Unarmed Combat and the like, or any skill marked **Unarmed attack**);
- attack spells.

Click a row to roll it.

Each row's edit button (the pen) sets its skill, a damage formula override and a hit bonus. The row's **Attack**, damage and **Critical** buttons roll each part on its own.

Ranged weapons use **Ammunition** from your inventory. Explosives use their linked skill to hit, their own damage, and spend one unit once the check is accepted.

## Inventory

Items are grouped and filterable (weapons, equipment, consumables, tattoos and patches, and so on). The **Loot boxes** count shows sealed boxes waiting to be opened (see [GM Guide](GM-Guide#loot-boxes)).

With **Determine Value** at rank 1 or more, a **By value** button sorts the inventory by gold value, most valuable first, without showing the values. Higher ranks show an item's History, the loot box it came from, and new items' values. See [[Item Value]].

Gear that belongs to a **gear set** says so on its sheet, with the set's bonuses and how many pieces you have on. See [[Gear Sets]].

## Abilities

This tab lists:

- your **race**, **class** and **backgrounds**;
- racial, class and other abilities;
- **achievements**.

Dropping a race, class or background on the sheet adds its abilities and its skills and spells. Replacing one removes the abilities that came with the old one.

## Effects

Buffs and debuffs are split into effects on you and effects from items.

- **Debuffs** have stacks. On a crawler frame, click a debuff to add a stack; right-click removes one.
- **Effects from items** apply while the item is held, or equipped for weapons, equipment and tattoos.
- **Disabled effects** show why: expired, broken, not equipped, rank too low, off, or only when cast.

See [[Effects and Rules]].

## Pets, Mounts & Minions

Drop a pet, mount or minion actor on the sheet, or make a new one. Followers appear under their crawler in the combat tracker and on its crawler frame. A vehicle is linked the same way; see [GM Guide](GM-Guide#vehicles).

## Biography

This tab holds:

- your story: past trauma, loose ends, regrets;
- details: gender, pronouns, deity, sponsors, and clubs and societies;
- notes.

Personal spaces are their own actors now (see [[Personal Spaces]]). Text from the old Personal Space fields was moved onto the crawler's space.

## Identifiers

Item and effect sheets have an **Identifiers** section on their Effects tab. It shows:

- the Foundry UUID, for `@UUID` links and macros;
- the compendium the document came from;
- the CrawlSpace database ID, for imported documents.
