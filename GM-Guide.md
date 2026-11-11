
## Party and crawler frames

You choose who is in the party: right-click a crawler in the Actors sidebar and choose **Add to Party** or **Remove from Party**. Members have a small party icon next to their name.

Until you add anyone, the party is guessed:

- the crawlers players own;
- or every crawler, when none is owned.

Anyone you removed is left out.

Party members get a **crawler frame** beside the scene list. A frame shows:

- health and mana;
- Evade, DR and level;
- active effects;
- followers.

From a frame you can:

- **Set health:** drag the bar or use the arrow keys, in 10% steps (GM only).
- **Change debuff stacks:** click an effect icon to add a stack, right-click to remove one, Shift-click to remove all.
- **Open the sheet:** click the crawler's name.
- **Move the panel:** drag its header; double-click puts it back.

The party is also who **Party Upkeep**, **Auto-loot** and **Time & Timers** act on by default.

## Party Upkeep

The campground button in the left controls column (under Journal) opens **Party Upkeep**. Select the crawlers taking part, then choose an activity:

| Action | Does |
| --- | --- |
| Short Rest (2 h), Long Rest (8 h), Full Rest (30 h) | Restores health and mana, clears debuffs that rests clear, and advances the clock once for everyone. |
| Hourly Recovery | Calm hourly recovery for a number of hours. |
| Enter Safe Room | Safe-room advancement: each marked skill and spell rolls d20 against its rank. |
| End Session | End-of-session advancement. |
| End Floor | End-of-floor advancement and the next floor. |
| Grinding | Productive hours, overtime and fatigue (see below). |
| Assign Stat Points | Spends banked stat points (from floor 3). |
| Level Up | Raises the level and banks stat points. |
| Crawler Awards | AI Favor, popularity, achievements and loot boxes (see below). |
| Time & Timers | The clock and countdowns. |
| Auto-loot | Random loot box drops. |
| Item Generator | Rolls an item for a tier and floor. |

Advancement rolls show the modifiers that applied, such as race or class bonuses on end-of-floor checks. When untrained (Rank 0) skills are marked, you choose one to learn at Rank 1; the other untrained skills are removed.

**Allow player upkeep without time skips** (in the system settings, off by default) lets players request upkeep for crawlers they own. Each request posts to chat with **Approve** and **Decline**. Player upkeep never advances the clock.

## Time and timers

**Time & Timers** is the hourglass in the left controls column, or the button at the top of the combat tracker.

- **The clock.** Days are 30 hours long.
  - **Start** runs the clock in real time while a GM is connected.
  - Foundry's pause stops it, and so does an active combat.
  - Disconnected time is not counted.
- **Floor collapse.** When the world has none, you are asked to set the floor-collapse countdown.
- **Countdowns.** Add, pause, adjust or remove countdowns. Each can be shown to players. Durations overflow automatically: 90 minutes becomes 1 h 30 min, and 30 hours becomes 1 day.
- **Skip time.** Advances the clock once for everyone. Select crawlers to include them in a rest or a safe-room visit.

Cooldowns, effect durations, regeneration and countdowns all run off Foundry's world clock, so they stay in step. Conditional durations also end on their events:

- entering a safe room;
- a long rest;
- leaving the floor;
- being healed.

## Grinding

Grinding covers:

- **Productive hours.** The first five hours are productive.
- **Overtime.** Each hour after that needs an Endurance check, and a failure adds Fatigued.
- **Map/guide aid.** Neighborhood adds 1 hour and Borough adds 2.
- **Assigning hours.** Assign the productive hours to skills and spells, then resolve the daily advancement checks.
- **Banked progress.** Hours bank toward levels. **Start a new grinding day** keeps banked progress.

## Crawler Awards

**Crawler Awards** opens from Party Upkeep. It does three things:

- **AI Favor and Popularity.** Enter a total, or `+5` / `-2` to adjust.
- **Achievements.** Award a premade achievement (drop one from a compendium) or write a custom one. The System AI announces it in chat.
- **Loot boxes.** Award a box in one of three ways:
  - generate a new box;
  - give a box with prepared contents;
  - give a named box whose contents roll when it is opened.

  You can link the achievement's reward to the box. On floors 2 to 18 the box can include Gold.

The award card has **Undo award**. It works until the box is opened.

## Loot boxes

A loot box item has a tier and a type. On its sheet:

- **Prepare contents** generates the contents (preview, reroll, edit), lets you drop items in yourself, or blind-generates them sealed and unseen.
- With nothing prepared, the contents roll for the box's tier and type when it is opened.
- **Open box** opens it. Boxes usually open during Safe Room upkeep.

**Auto-loot** rolls a chance per party crawler. A hit gives a sealed box of a weighted tier and a random allowed type. Box types can be allowed for everyone or per crawler. Its timer can roll automatically every so many minutes of play; play time counts while you and at least one player are online.

The **Item Generator**, at the bottom of the Items sidebar and in Party Upkeep, rolls an item for a tier, floor and type. The item goes into the Items directory.

## Mobs, bosses and NPCs

- **Mob sheet:**
  - kind (mob or boss) and boss tier;
  - stat points by level, with a budget counter;
  - health slots and health per slot;
  - to hit;
  - attacks with an area and a debuff on hit. In combat, a mob's or boss's **Attack** button declares the attack (see [Combat](Combat#mob-declarations)). Damage formulas are covered in [[Damage Formulas]];
  - abilities, items and tags.

  Mobs get 3 stat points per level; bosses get their tier's points.
- **NPC sheet:** job, notes and description. Drop a Mob actor on it to use that mob as its stat block.
- **Tokens:** **Make token**, in every actor sheet's menu and the Actors sidebar's right-click menu, turns a portrait into a ringed token (see [Player Guide](Player-Guide#making-a-token)).
- **Flavor text** shows on Shift-hover. Mobs and NPCs without flavor text show their description instead.

## Minions, pets and mounts

- **Pets, mounts and vehicles** are their own actor type. Link one to a crawler by dropping it on the crawler's sheet.
- **Raise as Minion** effects raise a dead creature's token as the caster's minion. A raised minion can be moved and rolled for by its caster's owner, but only the GM can change it. It falls dead when its condition ends or when it is released.
- **Light** effects give the token light, with bright and dim radius in feet.

## Conditions

Debuffs replace Foundry's core status effects. They:

- stack;
- deal Clean Up damage;
- apply check penalties;
- respect immunities. An immune creature shrugs off a debuff, and the System AI says so in chat.

To hand out a debuff or buff:

- drag it from an item card or sheet onto a token;
- or use the crosshair button on an item card to apply it to your targets.

## Grid calibration

For a map with a grid printed on it:

1. Choose **Calibrate grid from the map**. It is in the token controls, and on the Grid tab of the scene's configuration.
2. Place an anchor on a printed grid intersection.
3. Click three squares across, then three squares down.
4. Fine-tune the scale while checking the four corners.

The map is scaled and shifted to match Foundry's grid. This works on square grids only.

## Settings

| Setting | Default |
| --- | --- |
| Auto-advance combat phases | On |
| Allow player upkeep without time skips | Off |

The crawler frames can be shown or hidden from the frame's own header.
