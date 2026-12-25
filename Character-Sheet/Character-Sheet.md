
The crawler sheet has a sidebar, which is always visible, and icon tabs. Hover an icon to see its name.

![The crawler sheet](images/Character-Sheet/sheet-overview.png)

1. Stat block: enhanced, unenhanced and modifier
2. Health slots, each with its points
3. Shield slots
4. Mana, current and max
5. Evade, DR and Shield; Move, Step and Actions below
6. Immunities, Vulnerabilities and Resistances, with Edit
7. Upkeep
8. Kills
9. Character tab
10. Actions tab
11. Inventory tab
12. Skills tab
13. Spells tab
14. Abilities tab
15. Effects tab
16. Biography tab (the Stats tab is beside it)


## Sorting tables

Click a column header on a sheet's tables (skills, spells, inventory, abilities and the like) to sort by that column A–Z. Click again for Z–A, and again for your own order. The mark, hotlist, add and browse columns don't sort. Drag rows to set your own order. Dragging a row while a table is sorted keeps the order shown, so you can sort first and then adjust. Each table remembers its sort for you.

## Sidebar

- **Stats:** each stat shows its unenhanced score, its enhanced score after effects, and its modifier. Click one to roll a check. The unenhanced score includes [Base Stat Bonus](Effects-and-Rules#base-stat-bonus) rules from a race, class or item; hover over it to see how much. Type the full score you want, and only the crawler's own part is saved. Overrides live under **Calculations and overrides**. A number typed there replaces the calculated total, so bonuses from items and effects to max mana, DR, Move or Step don't show until you clear it.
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
- The **Kills** button: counts the crawler's kills by kind, from floor bosses down to crawlers, with − and + buttons. They show as skulls, stars and daggers on the crawler frame, and count themselves when the crawler lands a killing blow (see [GM Guide](GM-Guide#skulls-and-stars)).

## Skills and Spells

- **Ranks.** Each row shows a base rank and the rank after effects (the arrow). The base rank includes ranks your race and class give; typing a new base rank keeps those added on top. The enhanced rank is what you roll.
- **Rank 0.** A skill at Rank 0 (no enhanced ranks either) rolls at Disadvantage. Any use of it, success or failure, marks it for advancement. The usual upkeep rules apply: you choose one untrained skill to learn, and the others are removed. Taunting or Catching without the skill on the tutorial floors (1 to 3) adds it at Rank 0 this way.
- **Rank cap.** Ranks stop at 15. A race or class exception lifts linked skills to 20 from Floor 7.
- **Marked for advancement.** A successful use marks a skill or spell. Marked rows roll to advance during upkeep.
- **Rank upgrades.** Rank 5, 10 and 15 upgrades are listed on the item, and written at the end of its description under a **Rank upgrades** heading. Roll cards leave that list out, and the sheet's rows don't repeat it. An effect with a rank requirement switches on when that rank is reached.
- **Range.** Skills and spells have a Range. Each Rank upgrade row has a **Range** box that replaces it from that Rank ("90 ft" at Rank 10), and [Range rules](Effects-and-Rules#range) add feet on top. The spell table shows the range in use in bold teal; click into it to edit the range as written.
- **Cooldowns.** These start only after the skill or spell is actually used, or, for a damage effect skill, when an attack is made with it ticked. A cooldown can get shorter at Rank 5, 10 and 15. A running cooldown darkens the item's icon with a clockwise sweep, on its hotlist button and its row, and an hourglass by its name shows the time left on hover, with a reset button. See [Seeing a cooldown](Effects-and-Rules#seeing-a-cooldown).
- **Spells** cost mana:
  - Muted crawlers can't cast.
  - A spell you can't afford warns instead of casting.
  - Scrolls cast without being learned, and cost no Mana. A scroll is used up when it casts (see [Hotlist and Actions](Player-Guide#hotlist-and-actions)).
  - Tomes teach their spell. Using a tome adds the spell to your Spells tab at the tome's Rank, and uses the tome up. From then on it is your own spell: it costs Mana to cast and advances like any other. A crawler who already knows the spell keeps the tome. A blank tome asks which spell and Rank it teaches when it's added to the sheet.
- **Cast options.** A spell can offer more than one way to cast it, each with its own Mana cost, from a Rank. For example, a missile spell might offer 3, 4 or 6 Mana from Rank 5, each firing a different number of missiles. When you cast it, you pick the option:
  - on a chat card with a button for each option; or
  - in a popup before the cast.

  The GM picks which with the **Spell cast options** setting (see [GM Guide](GM-Guide#settings)).
- **Damage types by Rank.** A skill or spell's damage types can change at Rank 5, 10 and 15, or be several at once. Each type meets the target's resistances on its own (see [Damage types](Damage-Formulas#damage-types)).
- **Inherent spells** are granted by an effect or by setting a spell's usage to **Inherent**. They cast without mana and show which item grants them.
- **Damage effect skills** change attacks made with other skills. They appear as a tick-box option in that attack's roll dialog. They add their damage (and optionally their rank to hit), or multiply the attack's base dice or its total. One with a condition, such as the target's health being low enough, ticks itself when the condition is met and can't be ticked when it isn't. See [Damage effect skills](Damage-Formulas#damage-effect-skills).
- **AI Favor.** A skill or spell with an AI Favor rating shows an **AI Favor** tag when its row is expanded. "(no Damage Effect)" means uses with a Damage Effect ticked don't count. The rating is set on the item sheet's details. See [AI Favor](Combat#ai-favor).

  ![A spell row with its AI Favor tag](images/Character-Sheet/ai-favor-tag.png)
- **Fill skill damage from compendium** copies damage formulas onto skills and spells that are missing them.

### Damage and healing formulas

Formulas use Foundry dice notation plus a few CrawlSpace terms:

![A spell sheet's Damage/Healing block](images/Character-Sheet/spell-damage-block.png)

1. Damage formula
2. Healing box: the formula heals instead
3. Damage types
4. Area box: shows the Area block
5. Rank upgrades: damage, cooldown, range and text at Rank 5, 10 and 15
6. Damage types that change at a Rank (here Fire and Force from Rank 10)
7. The Area block, with its templates


- `RANK`: the current rank.
- `RANK_DIE`: the die for the current rank (Core Rulebook p.176).
- Stat names.

A healing formula is in health slots.

See [[Damage Formulas]] for every word you can use, how weapon and skill damage combine, and how critical hits double dice.

When an attack does several damage types, the damage is split evenly between them, rounded down. Each part meets the target's resistances on its own.

### Spells with their own tools

A few spells do more than post a card:

- **Torch.** Casting gives the caster the Light condition for the spell's Rank and places a **light orb** token next to them. Only the caster's owners and the GM can move the orb. While you drag it, a line runs from your token to the orb: green within the spell's range at your Rank, red beyond it. When you move, an orb that would fall out of reach trails behind you along your path; right-click the orb to lock it in place (a padlock shows), and again to let it follow. The cast card keeps a **Place light orb** button, which also brings back an orb that was removed. The **Torch orb follows its caster** setting turns the trailing off for you.
- **Puddle Jumper.** Casting asks where you'll appear: the token preview follows your cursor, and the spot must be in sight and within reach for your Rank. Then pick up to three party members you can see to bring along; each player is asked first. The card shows the countdown and a **Resolve teleport** button. Everyone lands on the nearest free spaces that can be reached without crossing walls; if there isn't room for everyone, you're asked for another spot. With the Sequencer and JB2A modules active, each traveller vanishes where they stood and appears where they land, on every screen.

## Attacks

The Attacks table is built from:

- your weapons, using the skill each weapon names;
- unarmed skills (Pugilism, Unarmed Combat and the like, or any skill marked **Unarmed attack**);
- attack spells.

Click a row's picture to roll it. Click its name to expand it. The row's **Attack**, damage and **Critical** buttons roll each part on its own; hover the damage button to see its damage types.

Rows are built for you from your gear, skills and spells, and they have no edit button. To change how an attack works, edit the weapon, skill or spell itself. **Add attack** at the top of the table makes a custom row: its editor opens once, to set its skill, a damage formula and a hit bonus. A custom row can be deleted (the bin) but not edited again, so delete it and add a new one to change it.

### Bombs and explosives

Explosives (consumables whose **Type** mentions explosives, a bomb or a grenade) need no skill to own or use. Their attack is thrown: it uses your **Throwing** skill, or DEX if you don't have it, never the skill named in their details. They do their own damage, and spend one unit once the check is accepted.

- **Area.** Tick the **Area** box in the bomb's Damage block to give it an area (a 10 ft circle until you change it in its Area editor). Place it from the attack card, as for special ammunition. The card keeps the area, so it still places after your last bomb is gone. A Splash area does half damage; see [Areas and auras](Combat#areas-and-auras).
- **Handling.** Before each throw you're asked whether to roll a handling check first: **Yes** rolls it and then throws, **No** just throws, and closing the prompt throws nothing.
- **Handle** on the attack row rolls the same check on its own: an unopposed INT check with Explosives Handling (or the handling skill the bomb names) against the floor's Difficulty. On a failure the GM is shown your skill's description and decides what happens.

### Ammunition

**Ammunition** is its own item type: a kind (Arrow, Bolt, Bullet and so on) and a quantity, one item per round.

- A ranged weapon names the kind of ammunition it takes, in its Details.
- On the Attacks row, the ammunition button shows what is loaded. Click it to pick from the matching ammunition you carry. Each attack spends one.
- **Special ammunition** can add damage, add or replace damage types, pierce armor, or count as magic. Its Rules tab conditions show on the attack card, and an Apply Condition rule on it fires only for attacks that spend it. It can have an **area**, placed from the attack card like a spell's.
- **Infinite** ammunition (a box on the ammunition item) is never spent or removed, even at 0, and counts as loaded while empty. Its attack row shows ∞ instead of a count.
- Special ammunition with no kind fits any weapon that takes ammunition. A consumable named as a weapon's ammunition still works too.

## Inventory

Items are grouped and filterable (weapons, equipment, consumables, tattoos and patches, and so on). The **Loot boxes** count shows sealed boxes waiting to be opened. For the GM it is a button that lists the boxes, to edit what's sealed in one before it is opened, to remove one, or to give an empty one (see [GM Guide](GM-Guide#editing-a-box-a-crawler-already-holds)).

Drop an item anywhere on the sheet, or on the crawler's token, to add it: from the Items sidebar, a compendium, a journal link or another inventory. One dragged from another actor moves; hold Ctrl to copy it instead. A player can drop on someone else's crawler only an item of their own.

Items added from the Compendium Browser or dropped on the sheet join a matching stack instead of becoming a new item: consumables, ammunition, loot, materials and empty loot boxes of the same tier stack when the name (and compendium source) match. Weapons, armor, tattoos and equipped stacks stay separate.

With **Determine Value** at rank 1 or more, a **By value** button sorts the inventory by gold value, most valuable first, without showing the values. Higher ranks show an item's History, the loot box it came from, and new items' values. See [[Item Value]].

Gear that belongs to a **gear set** says so on its sheet, with the set's bonuses and how many pieces you have on. See [[Gear Sets]].

### Mana potions

A consumable's **Mana restored** field takes a number (`10`), a percentage of max mana (`50%`), **Full**, or dice (`1d4`). A Mana Potion with the field left blank fills mana. Mana already above max isn't lowered.

A potion that was added as a **Loot** item becomes the consumable of the same name the first time it's used.

### Torches and lanterns

Gear with a [Light](Effects-and-Rules#light) rule lights your tokens. A lantern (a light with no duration) shines while it is equipped. A torch (a light with a duration) starts unlit, and a whole stack of torches is one item: lighting it lights one torch.

- **Token HUD:** right-click your token. A flame button heads the left column when you carry light gear. Click it to light a torch, or to put out the one that is lit; it is highlighted while a light is on, and its tooltip shows the time left. Lighting equips the item.
- **Effects tab:** the switch on the light's effect does the same.
- **Burning:** a lit torch counts down on the game clock (the GM advancing time, upkeep, rests, combat rounds), not in real time. Put out or unequipped, it keeps the time it has left. When it runs out, the light goes out, the stack loses one torch and a chat line says how many are left. The last one is removed.

### Skill and stat potions

A crawler may drink two skill potions and two stat potions over the crawl. The Inventory tab counts each: it turns orange when full and red past the limit. Drinking a third of either kind asks the GM to **Allow** or **Refuse**; refused, or with no GM online, the potion isn't drunk. The **Potion limit** setting turns the counters and the question off.

A consumable's **Counts toward potion limit** field says which kind it is. **Auto** goes by the name: skill potions by theirs, and names such as "Strength Potion" or "Potion of +1 DEX" as stat potions. Earth Hobby Potions never count.

When a skill potion is made, imported into the world or added to a sheet, it asks which skill it raises:

- **The listed skills**: one skill, or several (Ctrl-click) to choose from when it's drunk.
- **Chosen when drunk**: any skill.
- **Random**: any skill, picked when drunk.
- **Random from the crawler's own**: one of the skills already on the sheet.

A stat potion asks for its stat. A name that already says it ("Potion of +2 Lockpicking", "Strength Potion") fills it in without asking. The item sheet has the same choices, and an **Amount** to override the "+N" in the name.

Drinking one raises the skill's Rank by the potion's amount, up to 15 (a Max potion makes it 15), or adds it to the stat. A crawler without the skill learns it at that Rank. Closing the skill choice leaves the potion undrunk. A potion set to one skill or stat is named after it: "+2 Skill Potion of Lockpicking".

## Abilities

This tab lists:

- your **race**, **class** and **backgrounds**;
- racial, class and other abilities;
- **Forms**, when an item lets you take on another race or class (see below).

Dropping a race, class or background on the sheet adds its abilities and its skills and spells. Replacing one removes the abilities that came with the old one. Some races and classes ask you to choose when they are applied, such as a subrace or "+2 to a stat of your choice" (see [Player Guide](Player-Guide#adding-a-race-class-or-background-later)).

Achievements are on the [Biography](#biography) tab.

### Forms

An item with the [Adopt a race or class](Effects-and-Rules#adopt-a-race-or-class) rule, such as a shapeshifter's race, adds a **Forms** section:

- **Current** shows the form you have taken on, if any. **Change back** ends it.
- **Library** lists the forms you have learned. **Take on** adopts one.
- **Learn from targeted tokens** adds the race or class of the tokens you target. You can also add one by name.

A form brings its stat bonuses, skills and benefits, as the rule sets. When you reach a new floor, a form that lasts "until the next floor" ends and asks you for a new choice.

## Effects

Buffs and debuffs are split into effects on you and effects from items.

- **Debuffs** have stacks. On a crawler frame, click a debuff to add a stack; right-click removes one.
- **Effects from items** apply while the item is held, or equipped for weapons, equipment and tattoos.
- **Disabled effects** show why: expired, broken, not equipped, rank too low, off, or only when cast.

See [[Effects and Rules]].

## Pets, Mounts & Minions

Drop a pet, mount or minion actor on the sheet, or make a new one. Followers appear under their crawler in the combat tracker and on its crawler frame. A vehicle is linked the same way; see [GM Guide](GM-Guide#vehicles).

How pets level, fight and are tamed, how mounts are ridden, and how minions take commands are on [Pets, Mounts and Minions](Pets-Mounts-and-Minions).

## Lajabless day and night

A crawler whose race is Lajabless has a sun or moon button beside the race field. Click it to swap between two conditions:

| Condition | Stats | Spells |
| --- | --- | --- |
| **Lajabless: Day** | +5 INT, half Strength | Cost half Mana |
| **Lajabless: Night** | +5 STR, double Strength | Cost double Mana |

- Only one is on at a time. Turning one on from the status list removes the other.
- The +5 is a racial bonus, so it shows in the **Unenhanced** score.
- Strength is halved or doubled after its bonuses are added, in both the Unenhanced and Enhanced scores. Halves round down.
- For example, with 10 STR of your own and a +2 STR belt, Strength is 5 unenhanced and 6 enhanced by day, and 30 and 34 by night.
- Type the full score you want, as with any stat. The crawler's own part is worked out and saved.
- The spell table shows what each spell costs now. Click a cost to edit the one written on the spell.
- Drag the button to Foundry's hotbar to swap from there. Swapping isn't an action, so it doesn't go on the hotlist.

## Biography

This tab holds:

- your story: past trauma, loose ends, regrets;
- details: gender, pronouns, deity, sponsors, and clubs and societies;
- **achievements**, each with its reward beside its name as small chips (an item, a loot box, gold);
- notes.

Personal spaces are their own actors now (see [[Personal Spaces]]). Text from the old Personal Space fields was moved onto the crawler's space.

## Stats

The last tab (the bar chart icon) shows numbers the system keeps quietly as you play. Nothing is posted to chat and nothing here changes the game. Pets, mounts and minions keep the same numbers, shown under their **Notes** tab.

| Count | What adds to it |
| --- | --- |
| Encounters | Each fight the crawler took part in, counted when the combat ends. |
| Mobs killed | Every mob that died in a fight the crawler was in, whoever killed it. Four mobs die: everyone in the fight gets 4. |
| Killing blows | One per kill where the crawler's damage (or their pet's or minion's) dealt the last blow. Undo on the damage card takes it back. |
| Damage dealt and taken | Health slots lost through damage cards. |
| Healing done and received | Health slots healed through healing cards. Healing yourself counts as both. |
| Times Dying, Deaths | Dropping onto the last health slot; reaching 0 health. |
| Potions drunk, Scrolls read, Loot boxes opened | Each one used or opened. A stack of three boxes counts as three. |
| Gold gained | Every rise in gold. Spending doesn't take it back. |
| Deepest floor | The deepest floor the crawler has reached. |
| Rolls | Checks, attacks and defenses (Evade, Shield Block, Blade Clap) by result, from Critical Fail to Critical. An attack counts once: its natural 1 or 20, or its best result against its targets. A roll rerolled with AI Favor counts once, at its new result. |
| Answers to attacks | Evade, Shield Block, Blade Clap, Tank, Catch, Taunt and Intervene. |
| Skills and spells used | Each skill and spell, however it was used: sheet, Action HUD, hotlist, Attacks row or macro. A weapon attack counts its skill. Counts follow the item, so renaming it keeps them. |

The GM's **Reset** button starts a crawler's stats over at 0. Macros can read the numbers too; see [Macros and API](Macros-and-API#gamecrawlspace).

## Who sees a crawler's sheet

A crawler's **Configure Ownership** window has two choices besides Foundry's own:

| Choice | What the player sees |
| --- | --- |
| None | Nothing. |
| **Crawler Examine** | The crawler's name and portrait, its crawler number above its level, race and class, and its kills. |
| **Party Examine** | The crawler's card from the [party screen](Party-Screen), with its crawler number under its name and its kills above AI Favor and popularity: health and mana, Evade, DR and stats, conditions, AI Favor and popularity, immunities, vulnerabilities and resistances, skills and spells with their ranks, and the paper doll with the gear it wears. Hovering a piece of gear shows what it is and where it's worn, not what it does. |
| Observer | The whole sheet, read only. |
| Owner | The whole sheet. |

Neither examine choice shows the biography, achievements, backstory or the rest of the inventory, and the crawler's items don't open for them. Set a choice for each player, or for **All Players**. Crawler Examine is Foundry's Limited level under another name, and Party Examine is Limited with a CrawlSpace flag, so other systems and modules see both as Limited.

Foundry sends every actor's data to every player's computer. The examine views decide what the sheet draws, so a player with the browser console could still read the rest.

## Identifiers

Item and effect sheets have an **Identifiers** section on their Effects tab. It shows:

- the Foundry UUID, for `@UUID` links and macros;
- the compendium the document came from;
- the CrawlSpace database ID, for imported documents.
