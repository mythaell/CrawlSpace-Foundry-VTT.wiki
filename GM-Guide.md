
## Parties

**The players' party** is the one with crawler frames. Right-click a crawler in the Actors sidebar and choose **Add to Party** or **Remove from Party**. Members have a small party icon next to their name.

Until you add anyone, the party is guessed:

- the crawlers players own;
- or every crawler, when none is owned.

Anyone you removed is left out.

The party is also who **Party Upkeep**, **Auto-loot** and **Time & Timers** act on by default.

**Other parties** are rival or NPC crawler groups. They are only a name and their crawlers, and have no frames. They group crawlers on the [boss battle splash](Boss-Battles).

- **Parties window:** the group icon in the crawler frames' header (GM only). Name the players' party (unnamed, it shows as *Crawlers*), add, rename or remove other parties, and see who is **Solo**. Removing a party makes its crawlers Solo.
- **Choose Party…** in a crawler's right-click menu puts it in a party.

**Crawler mobs.** Tick **Crawler** on a mob's sheet for a GM-run crawler kept on the simpler mob sheet. It can join parties and stands with its party on the boss battle splash. It joins the players' party only when you add it.

## Crawler frames

Party members get a **crawler frame** beside the scene list. Every player sees the whole party's frames. A frame shows:

- health and mana;
- Evade, DR and level;
- active effects;
- followers;
- the crawler's players, beside its name (the **Player names in crawler frames** setting);
- **skulls and stars** for kills (the **Skulls and stars in crawler frames** setting).

From a frame you can:

- **Set health:** drag the bar or use the arrow keys, in 10% steps (GM only).
- **Change debuff stacks:** click an effect icon to add a stack, right-click to remove one, Shift-click to remove all.
- **Open the sheet:** click the crawler's name. This works only for users who can see that sheet.
- **Move the panel:** drag its header; double-click puts it back.
- **Collapse it:** the arrow in its header.

### Skulls and stars

Each kind of kill shows once, with **×N** for its count, most important first. Hover them for the full list.

| Mark | For each |
| --- | --- |
| Celestial star | Floor boss |
| Legendary star | Country boss |
| Platinum star | Province boss |
| Gold star | City boss |
| Silver star | Borough boss |
| Bronze star | Neighborhood boss |
| Gold skull | Leaderboard crawler |
| White skull | Crawler |

Count kills with **Kills** in the crawler sheet's sidebar. It opens a window with − and + beside each kind.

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

A rest or hourly recovery posts **one card for the party**. For each crawler it lists what the rest restored, plus what regeneration buffs (such as *You are full!* or *Replenish*) added while the time passed.

**Allow player upkeep without time skips** (in the system settings, off by default) lets players request upkeep for crawlers they own. Each request posts to chat with **Approve** and **Decline**. Player upkeep never advances the clock.

**Automate upkeep** (on by default) lets the upkeep buttons apply their changes themselves: rests heal and advance the clock, advancement rolls ranks, and Level Up raises the level. Turn it off to run upkeep by hand. Each time, you are asked whether to automate that action; if you decline, it is only noted in chat. Players' requests come to you with the same choice. This covers rests, advancement, grinding, Level Up and the timer panel's activities. The clock still moves there.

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
  - kind (mob or boss) and boss tier. Bosses get the [boss battle splash and health bar](Boss-Battles);
  - **Crawler**, for a GM-run crawler (see [Parties](#parties));
  - stat points by level, with a budget counter;
  - health slots and health per slot;
  - to hit;
  - attacks with an area and a debuff on hit. In combat, a mob's or boss's **Attack** button declares the attack (see [Combat](Combat#mob-declarations)). Damage formulas are covered in [[Damage Formulas]];
  - abilities, items and tags.

  Mobs get 3 stat points per level; bosses get their tier's points.
- **NPC sheet:** job, notes and description. Drop a Mob actor on it to use that mob as its stat block.
- **Tokens:** **Make token**, in every actor sheet's menu and the Actors sidebar's right-click menu, turns a portrait into a ringed token (see [Player Guide](Player-Guide#making-a-token)). **Make headshot**, next to it, crops a headshot for the boss battle splash (see [[Boss Battles]]).
- **Token size** follows the creature's size, as a number from 1 to 8 or its name (tiny to gargantuan): sizes 1 to 3 are smaller than a square, size 4 takes one square, and sizes 5, 6, 7 and 8 or more take 2×2, 3×3, 4×4 and 5×5. This applies to new and imported actors and when the size changes. A token you resized by hand keeps its size.
- **Flavor text** shows on Shift-hover. Mobs and NPCs without flavor text show their description instead.

## Minions, pets and mounts

- **Pets, mounts and vehicles** are their own actor type. Link one to a crawler by dropping it on the crawler's sheet. The link stays when the follower's sheet is edited.
- **Raise as Minion** effects raise a dead creature's token as the caster's minion. A raised minion can be moved and rolled for by its caster's owner, but only the GM can change it. It falls dead when its condition ends or when it is released.
- **Light** effects give the token light, with bright and dim radius in feet.

## Vehicles

A vehicle is a pet, mount or vehicle actor with its kind set to **Vehicle**. Drop the crawler driving it onto the vehicle to link them.

- **Sample vehicles** fills in Move, size, DR and occupancy from a list: skateboard, bicycle, motorcycle, sedan, sportscar, large truck, 18-wheeler or tank.
- **Ram**: target what to ram, then click **Ram** on the vehicle's sheet. The driving crawler rolls Driving (untrained if they don't have it) against each target's Evade. The damage grows with the vehicle's size and Move, plus the floor with a ram plate. The card says what the rammer and the people inside take.
- **Explosion**: a vehicle at 0% health explodes. Everyone inside takes Fire damage, and the vehicle's DR doesn't protect them.

## Race & Chase

**Race & Chase** (the chequered flag in the token controls, GM only) runs races and chases over several **legs**:

1. Select the racers' tokens and click **Add selected tokens**.
2. Add legs, and pick the skill for each leg.
3. In a chase, mark the **quarry**, and set its result for each leg.
4. Fill in each leg. Crawlers roll the leg's skill from the window, with their Move ÷ 10 added, or you type the total. NPCs and mobs don't roll: they take a set result from the stat you choose, the floor and their Move.

- **Race:** each leg places everyone, and the lowest total of places wins.
- **Chase:** each chaser gains or loses **Ground** by how well they rolled against the quarry. 4 Ground catches the quarry early, and -4 loses it. After the last leg, any lead catches it. A Critical Fail takes the chaser out.

**Post to chat** shares the standings. **Start over** clears everything. The race is saved with the world, so it survives a reload.

## The minimap

The minimap is a round blue radar in the corner, showing the whole viewed scene in blueprint blues, with a dot for each token. Players see the tokens they can see; the GM sees all of them. Drag it to move it. **Minimap** in the token controls hides or shows it for you.

The [[CrawlSpace Atlas]] module replaces it with its own minimap when it is active.

## Conditions

Debuffs replace Foundry's core status effects. They:

- stack;
- deal Clean Up damage;
- apply check penalties;
- respect immunities. An immune creature shrugs off a debuff, and the System AI says so in chat;
- carry their own rules, such as Disadvantage or attacks against them with Advantage (see [Effects and Rules](Effects-and-Rules#rules-built-into-the-standard-debuffs)).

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

## Journals for places

Neighborhood, borough, city, province, country and floor journals hold your adventure locations, their quarters and mob tables. See [[Atlas Journals]].

## Settings

The system settings are grouped into boxes:

| Box | Setting | Scope | Default |
| --- | --- | --- | --- |
| Crawler Frames | Player names in crawler frames | Each user | On |
| Crawler Frames | Skulls and stars in crawler frames | Each user | On |
| Combat | Auto-advance combat phases | World | On |
| Boss Battles | Boss battle when a boss encounter starts | World | On |
| Boss Battles | Boss health bar | Each user | On |
| Boss Battles | Boss battle sound | World | The bundled sound |
| Boss Battles | Play sound bites | Each user | On |
| Upkeep | Automate upkeep | World | On |
| Upkeep | Allow player upkeep without time skips | World | Off |
| Compendiums | Homebrew compendiums | World | On |

**Homebrew compendiums** off removes the system's Homebrew Skills, Spells and Items compendiums from the world. Their entries already on actors stay. Changing it reloads the world.

The crawler frames can be shown or hidden from the frame's own header, and the minimap from the token controls.
