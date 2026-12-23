
## Parties

**The players' party** is the main one. Right-click a crawler in the Actors sidebar and choose **Add to Party** or **Remove from Party**. Members have a small party icon next to their name.

Until you add anyone, the party is guessed:

- the crawlers players own;
- or every crawler, when none is owned.

Anyone you removed is left out.

The party is also who **Party Upkeep**, **Auto-loot** and **Time & Timers** act on by default, and who the [party screen](Party-Screen) shows.

**Other parties** are rival crawler groups, or groups of players in the same world. Each party has its own crawler frames, [party screen](Party-Screen) and party chat. Players see only the party their character is in. They also stand with their party on the [boss battle splash](Boss-Battles).

- **Parties window:** the group icon in the crawler frames' header (GM only). Name the players' party (unnamed, it shows as *Crawlers*), add, rename or remove other parties, and see who is **Solo**. Removing a party makes its crawlers Solo.
- **Choose Party…** in a crawler's right-click menu puts it in a party.
- **Party shown:** the switch in the crawler frames' header picks which party's frames, party screen and party chat you see. Only you see it.

### Viewers

A **viewer**, such as a stream's audience, watches a party without a character in it. In the Parties window's **Viewers** section, pick the party each player watches. A viewer sees that party's crawler frames, its party chat and quest chats, and what its crawlers see on the canvas, including the party's explored fog. They get no rights to the crawlers' sheets. Give a viewer no character of their own.

To let a player look at a crawler that isn't theirs, use **Crawler Examine** or **Party Examine** in the crawler's Configure Ownership window (see [Character Sheet](Character-Sheet#who-sees-a-crawlers-sheet)).

**Viewers see private chats** (off by default) also lets viewers read the chats their party's crawlers have with each other and with NPCs, as the GM can.

**Crawler mobs.** Tick **Crawler** on a mob's sheet for a GM-run crawler kept on the simpler mob sheet. It can join parties and stands with its party on the boss battle splash. It joins the players' party only when you add it.

## Crawler frames

Party members get a **crawler frame** beside the scene list. Every player sees the whole party's frames. A frame shows:

![Crawler frames](images/GM-Guide/crawler-frames.png)

1. Health and Mana bars
2. Evade, DR, level, race and class
3. Effect icons (click adds a stack, right-click removes one)
4. Followers nested under their crawler
5. Player name
6. Party title, before or after the name
7. Kills: skulls and stars
8. Party screen, parties and collapse buttons


- health and mana;
- Evade, DR and level;
- active effects;
- followers;
- the crawler's players, beside its name (the **Player names in crawler frames** setting);
- its party title, given by the party leader (the **Party titles in crawler frames** setting; see [[Party Screen]]);
- **skulls, stars and daggers** for kills (the **Skulls, stars and daggers in crawler frames** setting).

The button in the frames' header opens the [party screen](Party-Screen). From a frame you can:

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
| Red dagger | Hunter or tourist |

![Kill marks in a crawler frame](images/GM-Guide/kill-marks.png)

*Two Borough bosses, three Neighborhood bosses, a crawler and two hunters or tourists.*

Kills count themselves. When damage from a crawler, or from its pet or minion, drops a hunter or tourist, or another crawler, to 0 health, that crawler gets the mark. When it drops a boss, every crawler in that crawler's party gets the star (a Solo crawler gets it alone), and the boss's level card lists that party. The card also has a **Crawler Awards** button, and you are asked straight away whether to open Crawler Awards for that party (**Later** closes the question; the card's button still works). A crawler is counted when its health reaches 0, even though it dies later (Dying, then Clean Up). Each victim counts once: a boss healed and killed again gives no more stars or levels, but its card still offers Crawler Awards and you are asked again. The damage card's **Undo** takes the count back (for a boss, it also deletes the level card and closes the Crawler Awards question), and damage applied with no attacker counts for nobody.

Change the counts by hand with **Kills** in the crawler sheet's sidebar. It opens a window with − and + beside each kind.

## The CarlRPG toolbar group

CrawlSpace's windows share one group in Foundry's left controls column, the d20 below **Journal** and a divider. Its buttons open a window without changing the canvas layer you're on.

![The CarlRPG toolbar group](images/GM-Guide/carlrpg-toolbar.png)

1. Party screen
2. Party Upkeep
3. Crafting
4. Leaderboard & Population
5. Time & Timers
6. Race & Chase
7. Start a boss battle
8. Encounter Tuner
9. The CarlRPG group button


| Button | Who sees it | Opens |
| --- | --- | --- |
| Party Screen | Everyone | The [[Party Screen]] |
| Party Upkeep | Everyone | [Party Upkeep](#party-upkeep), with the party crawlers the user can see |
| Crafting | Everyone | The [crafting window](Crafting) |
| Leaderboard & Population | GM; players while the GM shows the leaderboard | [Leaderboard and population](#leaderboard-and-population) |
| Time & Timers | GM | [Time and timers](#time-and-timers) |
| Race & Chase | GM | [Race & Chase](#race--chase) |
| Boss Battle | GM | The [boss battle splash](Boss-Battles) |
| Encounter Tuner | GM | The [Encounter Tuner](#encounter-tuner) |
| Table Tools | GM | [Table Tools](#table-tools) |
| PvP mode | GM | Turns [PvP mode](Combat#pvp-mode) on and off |

A button whose feature is turned off in the settings is left out.

## Table Tools

**Table Tools** in the CarlRPG controls gathers the GM's table rolls. Nothing applies itself: the GM clicks.

- **Call for a check:** pick a skill or stat, a Difficulty and who rolls. Each player gets a card to roll from.
  - **Party Check:** the party succeeds if half or more succeed. Each Amazing Success turns a failure into a success, and each Major Fail turns a success into a failure. No Help.
  - **Escalating Check:** give several Difficulties (12, 17, 22). Each roll earns every step it meets.
- **Falling:** select or target the tokens that fall and enter the feet fallen: 1d6 Bludgeoning per 10 ft, at most 20d6, and they land prone. Safe Fall prevents it.
- **Travel:** set the travel pace (Fast gives Disadvantage on Perception and Survival and no hiding; Slow gives Advantage) and add the hours travelled, which moves the clock. Past 10 hours in a day, travellers make Endurance checks.
- **Level awards:** when a Boss or a crawler is killed or a quest is completed, the GM gets a card offering the levels the book gives (for a crawler kill, 1d6 adjusted by the level gap, from 1 to 15).

## Party Upkeep

**Party Upkeep** is in the [CarlRPG group](#the-carlrpg-toolbar-group). It lists crawlers by party: the players' party first, then the other parties, then Solo crawlers. The players' party starts checked.

![Party Upkeep](images/GM-Guide/party-upkeep.png)

1. A party, with check-all and remove buttons
2. Drag crawlers or a folder of them here
3. Rest (hover a rest to see how long it takes)
4. Character Management: loot boxes, advancement, grinding, stat points, levels and awards
5. Loot Management (GM only)


- Check the crawlers taking part. A party's heading has buttons to check or uncheck the whole party, and to take it off the list. Each crawler can be taken off the list too.
- Drag crawlers, or a folder of them, from the Actors list to add them.
- Hover a rest button to see how long it takes. [Personal Space](Personal-Spaces) upgrades can shorten a Long Rest; the clock then moves only as long as the slowest crawler resting needs.

Then choose an activity. The buttons sit in three labelled boxes; players don't see Level Up, Crawler Awards or the Loot Management box.

| Box | Action | Does |
| --- | --- | --- |
| Rest | Short Rest (2 h), Long Rest (8 h), Full Rest (30 h) | Restores health and mana, clears debuffs that rests clear, and advances the clock once for everyone. |
| Rest | Hourly Recovery | Calm hourly recovery for a number of hours. |
| Rest | Meditate | Only with the [Mana Recovery](House-Rules#mana-recovery) house rule: an INT check for mana, once an hour. |
| Character Management | Open Loot Boxes | Opens every sealed loot box the checked crawlers hold. Nothing else changes. |
| Character Management | Skill Advancement (Mid-Floor) | Each marked skill and spell rolls d20 against its rank; Rank 5 and up can't advance this way. |
| Character Management | End Floor | End-of-floor advancement and the next floor. |
| Character Management | Grinding | Productive hours, overtime and fatigue (see below). |
| Character Management | Assign Stat Points | Spends banked stat points (from floor 3). |
| Character Management | Level Up | Raises the level and banks stat points. |
| Character Management | Crawler Awards | AI Favor, popularity, achievements and loot boxes (see below). |
| Loot Management | Auto-loot | Random loot box drops. |
| Loot Management | Item Generator | Rolls an item for a tier and floor. |

Safe-room advancement is in **Time & Timers**: choose *Safe room advancement* as the activity.

Advancement rolls show the modifiers that applied, such as race or class bonuses on end-of-floor checks. When untrained (Rank 0) skills are marked, you choose one to learn at Rank 1; the other untrained skills are removed.

A rest or hourly recovery posts **one card for the party**. For each crawler it lists what the rest restored, plus what regeneration buffs (such as *You are full!* or *Replenish*) added while the time passed.

**Allow player upkeep without time skips** (in the system settings, off by default) lets players request upkeep for crawlers they own. Each request posts to chat with **Approve** and **Decline**. Player upkeep never advances the clock.

**Automate upkeep** (on by default) lets the upkeep buttons apply their changes themselves: rests heal and advance the clock, advancement rolls ranks, and Level Up raises the level. Turn it off to run upkeep by hand. Each time, you are asked whether to automate that action; if you decline, it is only noted in chat. Players' requests come to you with the same choice. This covers rests, advancement, grinding, Level Up and the timer panel's activities. The clock still moves there.

## Time and timers

**Time & Timers** is in the [CarlRPG group](#the-carlrpg-toolbar-group), or the button at the top of the combat tracker.

![Time & Timers](images/GM-Guide/time-and-timers.png)

*The clock, the floor collapse and a second countdown.*


- **The clock.** Days are 30 hours long. The **Day length** setting can show time in 24-hour Earth days instead, so 30 hours reads as 1 day 6 hours. It changes only how time is shown and typed in: nothing lasts longer or shorter, and a day in rules text is still 30 hours.
  - **Start** runs the clock in real time while a GM is connected.
  - Foundry's pause stops it, and so does an active combat.
  - Disconnected time is not counted.
- **Floor collapse.** When the world has none, you are asked to set the floor-collapse countdown.
- **Countdowns.** Add, pause, adjust or remove countdowns. Each can be shown to players. Durations overflow automatically: 90 minutes becomes 1 h 30 min, and 30 hours becomes 1 day.
- **Skip time** is at the top of the window. It advances the clock once for everyone. Rests, grinding and safe-room advancement from here apply to the party's crawlers, each where it is now. Use the Personal Space sheet to move a crawler in or out of its space.

Cooldowns, effect durations, regeneration and countdowns all run off Foundry's world clock, so they stay in step.

**Once-a-day uses** follow the game clock too: grinding, Personal Space training rooms, meals, showers and the crafting tier boost all reset at each new game day. With a floor-collapse countdown running, a day turns over when the countdown reaches a whole number of days (8 days left, then 7, and so on). Without one, it turns over at whole days of game time. Days use the **Day length** setting. Conditional durations also end on their events:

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
- **Banked progress.** Hours bank toward levels, and the bank carries over from day to day.
- **Pets level too.** A level from grinding levels the crawler's pets as any level-up does, and the grinding card lists them. Only crawlers grind; pets, mounts and minions never take grinding hours.
- **Players choose.** When the GM starts grinding, each crawler's player gets the window on their own screen and assigns its hours; everyone chooses at once. The GM is told as each player confirms, then the GM's client rolls and posts the cards. Crawlers with no player online stay with the GM. A player who closes the window cancels grinding for everyone; one who leaves hands the choice back to the GM.
- **Grinding days follow the game clock.** A new grinding day starts by itself at each new day of the game clock, so there is nothing to reset. A day's grinding is capped at the day length.
- **Viewing and editing hours.** The hourglass beside **Level** on a crawler's sheet shows its hours toward the next level (3/5 is 3 of the 5 it needs). Click it for the **Grinding Hours** window: hours toward the next level, hours ground today, and the hours banked on each skill and spell. Change any of them by hand and **Save**. The GM can edit every crawler's hours; players edit their own crawlers'. Values stay whole numbers, today's hours within the day length, and a skill's bank within its rank (one hour at Rank 0).
- **When a saved edit reaches a level or a rank.** If the hours you changed now reach the crawler's next level, or a skill's or spell's banked hours now reach its rank, a window asks about each: **Level up?** and **Bow advancement?** (with the skill's name), one ticked line each. **Yes** runs what's ticked as grinding would: the level-up (1d2 for the party's single lowest-level crawler, its pets level too) or the advancement check, which spends the banked hours and counts as that skill's check for the day. Untick a line, or choose **No**, and the hours stay banked. Skills already checked today, or at their rank cap (such as the plain Heal spell at Rank 1), aren't asked about.

- **Atlas grinding zones.** With CrawlSpace Atlas, the Grinding window lists the map's grinding zones. Pick the zones the crawlers ground in and clear each one fully or by a percentage. Rooms are cleared nearest the crawlers first, and their mobs are marked defeated. See [Grinding zones](CrawlSpace-Atlas#grinding-zones).

Personal Space training rooms add their own hours to skills' grinding logs (see [Personal Spaces](Personal-Spaces#training-rooms)).

## Crawler Awards

**Crawler Awards** opens from Party Upkeep, or for the killer's party when a boss falls. One window can award several crawlers at once. It does three things:

![Crawler Awards](images/GM-Guide/crawler-awards.png)

1. AI Favor and Popularity
2. Award an achievement
3. Link the achievement's reward to the awarded box
4. Award a loot box: generate one, a prepared box, or a named box rolled when opened
5. Award


- **Crawlers.** The window lists the crawlers it opened for, their party and the players' party. Tick each crawler to award, or drop one from the Actors list onto the window. Every ticked crawler gets everything below.
- **AI Favor and Popularity.** Enter a total, or `+5` / `-2` to adjust. With several crawlers, each one's own value changes.
- **Achievements.** Award a premade achievement (drop one from a compendium) or write a custom one. The System AI announces it in chat. A crawler's achievements, on its Biography tab, show each one's reward beside its name.
  - **Linked rewards.** On an achievement item's sheet, drop items or loot boxes onto **Linked rewards** (or onto its Reward or Contains field). A crawler who receives the achievement receives them too, and undoing the award takes them back.
- **Loot boxes.** Award a box in one of three ways:
  - generate a new box;
  - give a box with prepared contents;
  - give a named box whose contents roll when it is opened.

  You can link the achievement's reward to the box. On floors 2 to 18 the box can include Gold. Tick **Roll Gold when opened** to leave a generated or prepared box's Gold to be rolled when the crawler opens it, instead of now.

  With two or more crawlers ticked, choose **Same box for everyone** (each gets a copy of one box) or **A different box for each**. A different box for each means:
  - **Generate** rolls a box per crawler, each previewed with its own **Reroll all**; **Blind generate** rolls them apart unseen.
  - **Prepared box** lets you pick a prepared box per crawler.
  - A named box already rolls its contents apart when each crawler opens it.

Each crawler gets their own award card with **Undo award**. It works until that crawler's box is opened.

A new achievement can play a sound for the crawler's own players: pick a file in **New achievement sound** (see [Settings](#settings)).

## Loot boxes

A loot box item has a tier and a type. On its sheet:

![Opening a loot box](images/Player-Guide/open-loot-box.gif)

*The crawler opens the box from its Details tab; the contents roll and post to chat.*


- **Prepare contents** generates the contents (preview, reroll, edit), lets you drop items in yourself, or blind-generates them sealed and unseen. The quantities you choose are kept as they are.
- **Sealed contents**, on the box's Details tab, is where the GM edits what is inside:
  - drop items from a compendium or the sidebar to add them: anything a crawler can carry (weapons, equipment, consumables, ammunition, tattoos, loot, crafting materials, crafting tables, even another loot box). Items dropped on **Crawler Awards** go in the same way;
  - change each item's **quantity**, or remove it. A quantity is a number or a roll formula such as `1d4`, `2d6+1` or `1d3*10`; a formula is checked as you type it and rolled when the box is opened (each box of a stack rolls its own), rounded down. An item in a box always gives at least 1, however low its formula rolls (`1d4-5` gives 1). The opening card shows each rolled count beside its formula. The item quantities in the **Crawler Awards** preview take formulas the same way;
  - set the **Gold to award**, or tick **Roll Gold when opened** instead;
  - **Save box contents**.

  Items and Gold stay sealed until the box is opened. Removing every item and the Gold makes the box roll its contents when opened instead.
- **Roll Gold when opened** keeps the items sealed but leaves the Gold to chance. Each box rolls its tier's standard Gold as it is opened (Bronze 1d10, Silver 1d10 × 100, Gold 1d6 × 1,000 and so on), whatever loot system the world uses, and adds it to the crawler who opens it. There's no Gold on Floor 1, in Earth boxes or in Celestial ones.
- A blank scroll (such as "Spell Scroll (Standard)") dropped into a box asks which spell it holds, and at what Rank.
- With nothing prepared, the contents roll for the box's tier and type when it is opened.
- **Open box** opens it. Boxes usually open during Safe Room upkeep.

### Loot box cards

Opening boxes whispers the GM one card listing everything that was opened, with a link to each item, and whispers each crawler's players their own crawler's loot. Each item has a line of its own, and the same item from two rolls of one box is one line. No box opens empty: contents that come to nothing roll again.

### Loot box animations

The optional **CrawlSpace Loot Boxes** module plays an opening animation for every box, for each tier and type (Custom boxes use the Adventurer box). The box opens, its items and Gold pop out, stay for a few seconds, then fly to the crawler's token, and the next box opens. Its module settings choose who sees what:

| Mode | What happens |
| --- | --- |
| Own boxes | Each player sees only their own crawler's boxes. All crawlers open at once, one box at a time each. The GM sees a progress bar, or (a sub-setting) everyone's boxes in split screen. |
| One crawler at a time | Everyone sees every box: all of one crawler's boxes, then the next crawler's. |
| Split screen | The screen is split into a part per crawler, and everyone watches all of them open at once. |

A box a player opens from their own sheet plays only for them. Each player's loot card waits until their boxes have finished opening.

### Editing a box a crawler already holds

A crawler's boxes aren't listed in the inventory, so the GM edits them from the **Loot boxes** count beside the Gold on the crawler's Inventory tab. For the GM it is a button: it lists every box the crawler holds with what is sealed in it.

- **Edit** opens that box's sheet on its Details tab. Change its **Sealed contents** as on any box, up to the moment it is opened.
- **Remove** takes the box away from the crawler, unopened, with everything sealed in it, after you confirm.
- **New box** gives the crawler an empty box and opens it. Award an empty box during a session and fill it later, between sessions. A box still empty when it is opened rolls its contents.

Players see the count only.

### Giving a box, step by step

1. Make or pick the loot box item, and set its tier and type.
2. Fill it: **Prepare contents**, drop items into **Sealed contents**, or leave it empty to roll when opened.
3. Give it: in **Crawler Awards**, choose **Prepared box** and drop it in. Or link it to an achievement as a reward, and award the achievement.
4. The crawler's **Loot boxes** count on the Inventory tab goes up. Until the box is opened, the GM can still change what's in it from that count (see above). The box opens during Safe Room upkeep, or with **Open box**.

**Auto-loot** rolls a chance per party crawler. A hit gives a sealed box of a weighted tier and a random allowed type. Box types can be allowed for everyone or per crawler. Its timer can roll automatically every so many minutes of play; play time counts while you and at least one player are online.

The **Item Generator**, at the bottom of the Items sidebar and in Party Upkeep, rolls an item for a tier, floor and type. The item goes into the Items directory.

**Generated item descriptions.** Every generated item, from any loot system, box, Auto-loot or the Item Generator, describes what it does in plain words, in blocks under a heading: **Benefits** (a list, for example *+1 Damage Resistance.*, *Resistant to Sonic damage.*, *Hide in Shadows +4 Rank while worn.*), **Unique Power**, **On-Use Ability** (a once-per-Floor Buff, reading a scroll or tome, drinking a skill potion), **Skill Description** and **Spell Description**, each entry with its name in bold. A block the item doesn't have is left out. Generated gear also gets an icon of the object it is: a Helmet shows a helm, a Ring a ring. The dice behind it are kept for the GM:

- **GM notes**: anything the generator leaves for you to finish or track, such as a Unique power's mechanics (with its suggested strength), a once-per-Floor Buff of Recovery or Restore, or a skill potion's Ranks. They show in a box at the top of the item's Description tab, to the GM only.
- **Loot generator rolls**: the full roll trace (box, category, each property roll) at the bottom of the item's **History** tab, to the GM only.

Items generated before version 0.9.9.46 kept the rolls in their description. They are rewritten in the new form when the GM loads the world, and sealed boxes rewrite theirs when they are opened; generated gear still showing its old automatic icon gets the matching one. A description you have restyled, or an icon you chose, is left alone.

### Loot Box Manager

The **Loot Box Manager** decides what every randomly filled loot box holds. Open it with **Loot Box Manager** under the Loot heading in Configure Settings, or with **Edit loot tables** in Crawler Awards.

It opens on its **loot systems**. The active one fills every box:

- **Default**: the built-in Item Generator.
- **Homebrew**: the community d100 reward-box tables, one per box type and tier from Bronze to Legendary. A row decides what's inside: gold, junk, named items, scrolls and tomes, skill potions, or a generated magic item. Box kinds and tiers with no table (Celestial, Boss, Quest and so on) use Default's contents. The Homebrew spell lists and random items come with this system.
- **Custom**: as many named systems of your own as you like.

Default and Homebrew never change. Editing one of them saves a new Custom copy. Only **Make active** changes the system in use. Switching to or from Homebrew asks to reload the world.

Each box (a kind and a tier) has **guaranteed rewards**, which are always inside, and **random rewards**, which are rolled a set number of times. A reward can be:

- an item;
- a Roll Table;
- a generated item;
- gold (dice, or the tier's gold);
- another box's table;
- nothing.

Weights can be a frequency preset or an exact number, and the editor shows each reward's chance.

The tools:

- **Quick Settings**, per system:
  - generosity (multiplies random rolls and gold);
  - extra rewards per tier;
  - gold on or off.
- **Loot Boxes**: search the boxes and edit one. You can duplicate, equalize weights, copy to other kinds and tiers, reset, and test roll.
- **Bulk Edit**: change many boxes at once, with a preview and undo.
- **Loot Simulator**: open a box up to 1,000 times without giving anything away. It shows how often each reward came up, the expected and actual odds, and gold.
- **Advanced**: the kind × tier grid. Select rows, columns or cells to copy, paste, reset or bulk edit.
- **Export and import**: export a whole system, its changes, some kinds or tiers, one box, or Quick Settings. Import previews the boxes, lists missing items, and can skip, replace, merge or make a new system.

What uses the active system:

- **Generate** and **Blind** in Crawler Awards;
- opening a box that was awarded without contents (named boxes, achievement boxes);
- **Auto-loot**.

Prepared boxes, and contents you choose yourself, are unchanged.

## Looting the dead

Players loot dead bodies by double-clicking their tokens (see [Player Guide](Player-Guide#looting-the-dead)). Any actor with the **Dead** status can be looted: a mob, an NPC or a crawler. The loot is its whole inventory, equipped or not, and a crawler's Gold.

**Bodies ready to loot.** To place a body that is dead from the start, put the token on the scene and give it the **Dead** status from its token HUD. With no killing blow on it, anyone may loot it at once. Fill its inventory first by dropping items on its sheet.

**Killer loots first.** With **Killer loots first** on (Configure Settings, under Loot), the crawler who dealt the killing blow, or whose pet or minion did, loots first:

1. When the body dies, the killer's head start begins. If it died in a combat that has started, the head start waits for the combat to end; until then only the killer may loot it.
2. If the killer opens the loot window, the body waits for them, however long they take. When they close it, anyone may loot. If they log off with it open, the same happens.
3. If they don't open it within **Killer's head start** (60 seconds by default), anyone may loot.

A body killed by damage you applied by hand, with no attacker, is open to everyone. Turn the setting off and anyone may loot any body at once. You can always change a body's inventory on its sheet.

Healing a body back above 0 health takes Dead away. If it dies again, the head start starts over.

### Mob gold and junk

A mob's sheet has a **Gold** field. Enter an amount and that is the Gold its body carries. Leave it blank and the Gold is rolled for the mob's **Floor** when it dies. Every mob also gets 1d6 **Misc. Junk** when it dies. Pets and minions roll nothing.

| Floor | Gold | Floor | Gold |
| --- | --- | --- | --- |
| 1 | None | 10 | 4d10 |
| 2 | 1d6 | 11 | 4d12 |
| 3 | 2d4 | 12 | 5d10 |
| 4 | 2d6 | 13 | 5d12 |
| 5 | 2d8 | 14 | 6d10 |
| 6 | 2d10 | 15 | 6d12 |
| 7 | 2d12 | 16 | 7d12 |
| 8 | 3d10 | 17 | 8d12 |
| 9 | 3d12 | 18 and deeper | 9d12 |

Each body rolls its own, and only once: healing it and killing it again rolls nothing more. Undo on the damage card that killed it takes the Gold and junk back. A mob you mark Dead by hand rolls too.

**Reward multiplier.** Beside the Gold field, **Reward ×** multiplies what the mob rolls when it dies, and **Applies to** picks **Gold**, **Junk** or **Gold and junk**. It starts at 1, the rolls as they are; set 10 for a very rich mob. Results round down. Gold you entered by hand isn't multiplied.

### The loot bag

A small gold bag at the bottom of a dead body's token tells a player their crawler may loot it now. Only those players see it: while the killer has first pick, only the killer's player; once that's over, everyone with a crawler. A body with nothing left shows none. You don't see it as GM.

## Loot chests

A **Loot Chest** is an actor that is only an inventory and some Gold, for chests, caches and stashes on a map. Create one in the Actors sidebar (type Loot Chest) and drag it onto the scene. Each copy you place has its own contents.

- **Fill it** by dropping items anywhere on its sheet or on its token: from the Items sidebar, a compendium, a journal link or another inventory. Set its Gold on the sheet.
- **Lock or unlock it** with the lock button on its token HUD (right-click the token) or on its sheet. While unlocked, players double-click it and loot it like a body. While locked, their loot window says so and nothing can be taken.
- **Give loot out yourself** with an item's hand button (pick the crawler and how many), or drag the item onto a crawler's token or sheet.

Each item in the chest has three switches on its row:

- **∞ Persistent**: taking it gives a copy and it stays, for something everyone may take, like a neighborhood map.
- **Lock**: crawlers see it but can't take it until you unlock it.
- **Eye**: pick which crawlers may see it. Everyone else doesn't know it's there. Pick none and everyone can.

The switches come off the copy a crawler takes.

## Compendium Browser

The **Compendium Browser** searches every compendium you can see, and the world's own documents too: the items, skills, spells, mobs and the rest in the sidebar, each on its own tab beside the compendiums' and marked **World**. Open it with the button in the Compendium sidebar, with **Shift+Space** (change it under Configure Controls), or with any **Add from database** or search button on a sheet. It opens on the matching tab, already filtered. Drop zones that had no button, such as loot box contents, achievement rewards, recipe ingredients, Awards and the Shop, now have one.

- **Tabs**: Skills, Spells, Items, Loot Boxes, Abilities & Actions, Races & Classes, Achievements, Bestiary, Pets & Mounts, Traps, Effects and Conditions.
- **Filters**:
  - search;
  - sort by any column;
  - tags (all or any);
  - checkbox groups such as stat, damage type, item type, slot, rarity and tier;
  - **Book**, when a tab's entries come from more than one book;
  - ranges such as price, level, floor, mana and DR;
  - which sources to search: **World** and each compendium.

  Prices show only to users who can see item values.
- Click a row to open its sheet, or drag it onto a sheet or the canvas. When the browser was opened from a window, each row has an **Add** button that adds it there.
- The Race, Class and Background **Browse** buttons on a crawler's sheet open it filtered to that type. Adding one applies it as if you had dropped it on the sheet.
- In [Atlas journals](Atlas-Journals), the **Browse** buttons on mob, boss, NPC, trap, item, reward and achievement lists open it on the matching tab. Adding an entry puts it on that list.
- From a macro: `game.crawlspace.openCompendiumBrowser(tab, preset)`.

The Compendium sidebar's own search also matches parts of words, as the browser does.

## Mobs, bosses and NPCs

- **Mob sheet:**
  - kind and boss tier. The kinds are mob, boss, **Feral God** (level 150) and **God** (level 250). Bosses get the [boss battle splash and health bar](Boss-Battles);
  - **Elite**, for a mob that acts like a boss (see below);
  - **Non-resident**, for a creature that is neither a crawler nor one of the dungeon's residents, such as hunters and tourists. It shows purple on the minimap;
  - **Crawler**, for a GM-run crawler (see [Parties](#parties));
  - stat points by level, with a budget counter;
  - health slots and health per slot;
  - to hit;
  - attacks with an area and a debuff on hit. In combat, a mob's or boss's **Attack** button declares the attack against the crawlers you have targeted, or opens the declaration dialog if none are (see [Combat](Combat#mob-declarations)). Damage formulas are covered in [[Damage Formulas]];
  - abilities, items and tags.

  Every stat starts at 1 for mobs, and at 5 for bosses and gods. Mobs get 3 stat points per level; bosses and gods get their tier's points. Changing the kind moves untouched stats to the new starting value.
- **Actions a round.** Bosses, gods and Elites take as many actions a round as there are crawlers in the party (in combat, the crawlers in the encounter). Their sheet shows the count, and the **Declare selected mobs** window shows how many they have left this round.
- **Declaring attacks.** Target a crawler, select the mob tokens that attack it, and click **Declare selected mobs** in the combat tracker (or run the **Declare Selected Mobs** macro from the **GM Macros** compendium). Pick their attacks and **Declare**; the window stays open for the next crawler. See [Combat](Combat#declare-selected-mobs).
- **Elites** look like any other mob on the minimap until you reveal them: right-click the token and use **Reveal as Elite** on its HUD. A revealed Elite is a cross on the minimap. Each placed token is revealed on its own.
- **NPC sheet:** job, notes and description. A new NPC's token is neutral and a new mob's is hostile; change it under the prototype token. Drop a Mob actor on it to use that mob as its stat block. Tick **Important** to show the NPC as a star on the minimap.
- **Tokens:** **Make token**, in every actor sheet's menu and the Actors sidebar's right-click menu, turns a portrait into a ringed token (see [Player Guide](Player-Guide#making-a-token)). **Make headshot**, next to it, crops a headshot for the boss battle splash (see [[Boss Battles]]).
- **Token size** follows the creature's size, as a number from 1 to 8 or its name (tiny to gargantuan): sizes 1 to 3 are smaller than a square, size 4 takes one square, and sizes 5, 6, 7 and 8 or more take 2×2, 3×3, 4×4 and 5×5. This applies to new and imported actors and when the size changes. A token you resized by hand keeps its size.
- **Crawler vision.** A new crawler's prototype token has vision on with a **60 ft** sight range, unless an import or copy already gave it a sight range or turned vision on. When a world first loads this version, crawlers with vision off and no sight range get the same; any other setting stays, and tokens already placed keep theirs. Foundry's own **Prototype Token Overrides** setting still wins.
- **Flavor text** shows on Shift-hover. Mobs and NPCs without flavor text show their description instead. A mob's or boss's card shows its **level** under its name. A crawler's Shift-hover shows its crawler number, name, level, race and class.
- **Races for mobs.** Mob and boss sheets have a **Race** box. A shapeshifter who touches the mob learns the race written there, and free text finds the closest race ("Blue-Skinned City Elf" finds Elf (City)). NPCs' races count too. When a crawler learns from a mob or boss that has no race (a shapeshifter touching it, say), you are asked, even when a player did it: use a compatible race (the likeliest by name is picked), create a new race now, or **later**, which adds an entry to your [To Do list](#to-do-list). The answer is remembered on the mob.

## Sorting and folders

The sort button beside the Actors sidebar's search goes round three orders. Players have the first two.

- **By name:** crawlers first, each followed by its pets, mounts and minions, then everyone else.
- **Manually:** the order you drag them into. A folder set to manual sorting keeps its own order too.
- **By level** (GM): crawlers first, then everyone else from the lowest level to the highest, inside folders as well. Each actor's level shows beside its name, and those without one, such as NPCs, come last.

**Move to folder**, at the bottom of the Actors and Items sidebars (GM), lists everything there that isn't in a folder. Search by name or filter by type, tick what to move (Shift+click ticks a range, **Select all shown** ticks everything listed), pick a folder or name a new one, and click **Move**.

## Bestiary

The **Bestiary** button at the top of the Actors sidebar (GM only), or **Bestiary** in an actor sheet's menu, opens every mob, boss and NPC as a portrait card:

- the world's own mobs (the Actors directory) and the mobs in the world's Actor compendiums;
- any module that adds its creatures as a source, such as the CrawlSpace Bestiary module.

The toolbar switches between **All**, **Homebrew** and each module's creatures, with a second filter for the book or compendium, and a search.

Each card shows its stat block on demand. From a card you can:

- open and edit the actor's sheet;
- pick its portrait or its token image;
- change its prototype token settings;
- open the token maker;
- drag it onto the scene to place a token.

A module's creature becomes a world actor, linked to its entry, the first time you edit it. A mob from a game compendium shows once while it is unchanged. Once you change it, your copy is listed as homebrew beside the original.

Opened from an actor's sheet, the bestiary can set that actor's portrait or token picture from a card.

A mob the books print twice is listed once, using the entry with art. A mob imported from a compendium that only has a placeholder portrait shows the entry's art.

**Import** on a card adds the creature to the Actors directory, in a Bestiary folder, linked to its entry. You can also drag its picture onto the scene.

### Bestiary portraits and tokens

With the CrawlSpace Bestiary module active, the Game Content compendium's mobs take the bestiary's portraits, and a token made from each by the token maker: the creature without its background on a light grey ring, its head, hands and weapons popping out over the top, and arms hanging down beside the ring.

- It runs on its own the first time the bestiary is active in a world, and again after the content module or the bestiary updates. An update replaces the compendium and loses its links to the pictures, so the window then says it's checking that the portrait and token links are still valid. Tokens already made are linked again without being redrawn, which takes seconds.
- A small window shows its progress. **Pause** carries on the next time the world loads; **Skip** stops it.
- Mobs with their own portrait or token keep them.
- **Make portraits and tokens** in the CrawlSpace settings runs it again.

## Encounter Tuner

**Encounter Tuner** (GM, in the [CarlRPG group](#the-carlrpg-toolbar-group)) says how many mobs to use for a fight. Pick a threat (weak, moderate, strong or overwhelming) and the party size (the players' party by default). It shows the count, and a table for other party sizes. The count is the party size times the threat's share, rounded down, and never below one.

![The Encounter Tuner](images/GM-Guide/encounter-tuner.png)


The [[CrawlSpace Atlas]] module uses it to size the mob groups that **Place mobs** puts in each room. Turn it off with the **Encounter Tuner** setting.

## Leaderboard and population

**Leaderboard & Population** (in the [CarlRPG group](#the-carlrpg-toolbar-group)) keeps two lists:

- **The Top Ten leaderboard**, with bounties. Type any names, add crawlers from the world, or start from one of the books' leaderboards and change it however you like. Players see it only after you **show** it, and you can post it to chat.
- **Crawlers remaining** on each floor. It can start from the counts in the books, estimated between them, and you can edit every number. When the party first reaches a floor with a count, a System Message in chat says how many crawlers remain (you can turn the automatic announcement off).

Turn both off with the **Leaderboard & crawler population** setting.

## Skill Creator

The **Skill Creator** is homebrew. It walks through making a new skill step by step, following the community "Homebrew Skill Flow Chart":

1. **Skill or spell**, and what it is for. A compare box finds skills and spells already made for the same purpose (the kind you are making first), so you can reflavor one instead.
2. Attack or utility, and its details: range, weapon or unarmed, stat, damage type and die, or targets. A **spell** also has a **Mana cost**, and its attack can use any stat (INT by default).
3. Optionally, a **damage effect**: tick **This skill changes attacks made with other skills**, name the attack skills, and choose whether it adds its damage, multiplies the base dice or multiplies the total. Give a multiplier (a number, or `RANK`), and optionally a condition (the target's health at or below a %). To change them at Rank 5, 10 and 15, fill in the Rank upgrades on the skill's sheet afterwards. See [Damage effect skills](Damage-Formulas#damage-effect-skills).
4. Optional limitations and a cooldown.
5. Upgrades at Ranks 5, 10 and 15.

A balance check at the bottom flags anything unusual as you go. **Roll a hobby** names the skill after a random Earth hobby. A spell is made as a spell item. Attack skills and spells made here are offered in the character builder's Combat step.

- **GM:** open it from the **Skill Creator** button at the bottom of the Items sidebar. The skill is made in the world.
- A hobby drawn from the **Hobby Tables** compendium has a **Make skill** button on its chat card. When a player's crawler drew it, the skill goes onto that crawler.
- **Players** can make a skill only for a crawler they own, from a hobby card or a macro (see [[Macros and API]]).

Turn it off with the **Skill Creator (homebrew)** setting.

## Minions, pets and mounts

Pets, mounts and minions have their own page: [Pets, Mounts and Minions](Pets-Mounts-and-Minions). In short:

- **Pets, mounts and vehicles** are their own actor type. Link one to a crawler by dropping it on the crawler's sheet. The link stays when the follower's sheet is edited.
- **Pets** level with their crawler, take a role (Tank, Aggressive or Utility), and are tamed and guided with Animal Handling. Their skills' Ranks follow the floor.
- **Mounts** are ridden with the **M** key.
- **Raise as Minion** effects raise a dead creature's token as the caster's minion. A raised minion can be moved and rolled for by its caster's owner, but only the GM can change it. It falls dead when its condition ends or when it is released. A minion follows its **command**, and carries on as a **Bereft** minion if its controller dies.
- **Clockwork Triplicate** splits a pet or minion into copies.
- **Light** effects give the token light, with bright and dim radius in feet.

## Vehicles

A vehicle is a pet, mount or vehicle actor with its kind set to **Vehicle**. Drop the crawler driving it onto the vehicle to link them.

- **Sample vehicles** fills in Move, size, DR and occupancy from a list: skateboard, bicycle, motorcycle, sedan, sportscar, large truck, 18-wheeler or tank.
- **Ram**: target what to ram, then click **Ram** on the vehicle's sheet. The driving crawler rolls Driving (untrained if they don't have it) against each target's Evade. The damage grows with the vehicle's size and Move, plus the floor with a ram plate. The card says what the rammer and the people inside take.
- **Explosion**: a vehicle at 0% health explodes. Everyone inside takes Fire damage, and the vehicle's DR doesn't protect them.

## Race & Chase

**Race & Chase** (in the [CarlRPG group](#the-carlrpg-toolbar-group), GM only) runs races and chases over several **legs**:

1. Select the racers' tokens and click **Add selected tokens**.
2. Add legs, and pick the skill for each leg.
3. In a chase, mark the **quarry**, and set its result for each leg.
4. Fill in each leg. Crawlers roll the leg's skill from the window, with their Move ÷ 10 added, or you type the total. NPCs and mobs don't roll: they take a set result from the stat you choose, the floor and their Move.

- **Race:** each leg places everyone, and the lowest total of places wins.
- **Chase:** each chaser gains or loses **Ground** by how well they rolled against the quarry. 4 Ground catches the quarry early, and -4 loses it. After the last leg, any lead catches it. A Critical Fail takes the chaser out.

**Post to chat** shares the standings. **Start over** clears everything. The race is saved with the world, so it survives a reload.

## The minimap

The minimap is a round blue radar in the corner, showing the whole viewed scene in blueprint blues, with a marker for each token. Players see the tokens they can see; the GM sees all of them. Drag it to move it. **Minimap** in the token controls hides or shows it for you.

Markers follow what the actor is:

| Marker | For |
| --- | --- |
| Green dot | Your own crawler |
| Blue dot | Other crawlers, and crawler mobs |
| Red dot | Hostile mobs and NPCs. Mobs are hostile unless their token is set neutral or friendly |
| White dot | Neutral and friendly creatures |
| Purple dot | Non-residents, such as hunters and tourists |
| Orange dot | Pets and mounts |
| White dot with a green X | Minions |
| Cross | A revealed Elite |
| Star (with a light outline, never smaller than 14 px across, so it shows when zoomed out) | An important NPC |
| Spinning, pulsing star | A feral god or god |
| Black X | The dead |

The [[CrawlSpace Atlas]] module replaces it with its own minimap when it is active.

## Chat Log

The [Chat Log](Player-Guide#chat-log) is the characters' messenger. As GM:

- **All chats (GM)** under **Chatting as** shows every chat. You can reply as any character in a chat.
- Dungeon staff and gods can message anyone without bumping fists first.
- **New quest chat** starts a chat for a quest (pick parties, single crawlers or both). Close it to hide it from the crawlers, and open it again later.
- Each party gets its own chat, which only its players and [viewers](#viewers) see.
- A GM has to be online for players to bump fists.
- Action items can use the **Bump fists** behavior, so a homebrew action can add contacts too.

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

### Monk's Little Details

The **Monk's Little Details** module can label the token HUD's status list. Turn on its **Alter the Token HUD status effects** setting (world, reloads). CrawlSpace fits the labelled panel to its statuses: names wrap to two lines, so the Long-Term injuries read in full, and the panel grows to hold every status. Its **Clear all** button removes every status from the token's actor. Leave its **Add extra statuses** setting off: those are D&D conditions CrawlSpace's rules don't use.

For a custom buff or debuff, make a **Condition** item. Its effect holds the rules and takes the item's name, picture, duration and stacks. Dropping it on an actor or token gives the condition, not the item.

## To Do list

The GM's **To Do** list is in the Journal Notes tools (the notes layer in the scene controls):

- type a note and **Add** it;
- tick one off as **Done**, **Remove** it, or **Clear done** to take away every ticked one;
- some entries come from the system, such as a race to create for a mob. Their **Do it** button brings back the prompt.

When the list has something on it, a small reminder shows when you log in. **Open** it or **Dismiss** the reminder.

## Grid calibration

For a map with a grid printed on it:

1. Choose **Calibrate grid from the map**. It is in the token controls, and on the Grid tab of the scene's configuration.
2. Place an anchor on a printed grid intersection.
3. Click three squares across, then three squares down.
4. Fine-tune the scale while checking the four corners.

The map is scaled and shifted to match Foundry's grid. This works on square grids only.

The scene configuration is tidied for CrawlSpace: the grid size is set on the **Grid** tab only (Foundry's own Grid Configuration buttons are gone; **Calibrate grid from the map** takes their place), and the **initial view position** is on the **Basics** tab.

## Creating items

The **Create Item** dialog lists the item types in three groups: **Physical Items** (weapons, equipment, consumables, ammunition, loot and so on), **Character Building** (races, classes, backgrounds, skills, spells, abilities) and **Other**.

## Journals for places

Neighborhood, borough, city, province, country and floor journals hold your adventure locations, their quarters and mob tables. See [[Atlas Journals]].

## Settings

The system settings are grouped into boxes:

![CrawlSpace settings, in groups](images/GM-Guide/settings.png)


| Box | Setting | Scope | Default |
| --- | --- | --- | --- |
| Crawler Frames | Player names in crawler frames | Each user | On |
| Crawler Frames | Skulls, stars and daggers in crawler frames | Each user | On |
| Combat | Auto-advance combat phases | World | On |
| Combat | Spell cast options | World | Chat card |
| Combat | Encounter Tuner | World | On |
| Combat | Size rule: classes apart | World | 4 |
| Combat | Action economy tracker | World | On |
| Combat | Hide Difficulties from players | World | On |
| Combat | Step and Move ruler colours | Each user | On |
| Combat | Warn when out of Actions | World | Off |
| Combat | Scroll chat to new cards | Each user | On |
| Combat | Attack card rolls only on the card | World | On |
| Combat | Pop out attacks on my crawlers | Each user | On |
| Combat | GM: pop out every attack card | Each user | Off |
| Boss Battles & Sounds | Boss battle when a boss encounter starts | World | On |
| Boss Battles & Sounds | Boss health bar | Each user | On |
| Boss Battles & Sounds | Boss battle sound | World | The bundled sound |
| Boss Battles & Sounds | New achievement sound | World | None (silent) |
| Boss Battles & Sounds | New quest sound | World | None (silent) |
| Boss Battles & Sounds | Play sound bites | Each user | On |
| Upkeep & Time | Automate upkeep | World | On |
| Upkeep & Time | Allow player upkeep without time skips | World | Off |
| Upkeep & Time | Day length | World | 30-hour dungeon day |
| Crafting | Crafting approval | World | The GM approves every craft |
| Crafting | Auto-approved crafts | World | Nothing listed |
| Crafting | Extra crafting categories | World | None |
| Loot | Killer loots first | World | On |
| Loot | Killer's head start (seconds) | World | 60 |
| Homebrew | Homebrew compendiums | World | On |
| Homebrew | Character builder homebrew | World | On |
| Homebrew | House rule: Mana Recovery | World | Off |
| Homebrew | Calm hours recover on the clock | World | On |
| Homebrew | House rule: Item Economy | World | Off |
| Homebrew | Personal Spaces (homebrew by TallJustin) | World | On |
| Homebrew | Personal Space training counts toward levels | World | On |
| Homebrew | Skill Creator (homebrew) | World | On |
| Homebrew | Gear sets (homebrew) | World | On |
| Homebrew | Determine Value perks at ranks 1 and 5 (homebrew) | World | On |
| Homebrew | Players see item gold values | World | Off |
| Leaderboard & Population | Leaderboard & crawler population | World | On |
| Other Settings | Party leader names the party | World | On |
| Other Settings | Party titles in crawler frames | Each user | On |
| Other Settings | Tooltip delay (milliseconds) | Each user | 600 |
| Other Settings | Action HUD | Each user | On |
| Other Settings | Torch orb follows its caster | Each user | On |
| Other Settings | Automated Animations defaults | World | On |
| Other Settings | Potion limit | World | On |

What the newer ones do:

| Setting | Does |
| --- | --- |
| Spell cast options | How a caster picks a spell's Mana option: a chat card with a button for each option, or a popup before the cast. See [Character Sheet](Character-Sheet#skills-and-spells). |
| Character builder homebrew | Off: the builder leaves out the system's own homebrew backgrounds, starting weapons, hand-to-hand skills and attack spells, wherever they are (the homebrew compendiums, or world copies from a CrawlSpace import). Book choices, and anything made in the world or other compendiums, stay. |
| Personal Space training counts toward levels | On: hours trained in a Personal Space training room also count toward the crawler's next level, as grinding hours do. Off: they only fill skill grinding logs. |
| Tooltip delay | How long the cursor rests on something before its tooltip shows. Tooltips hide a quarter second after you move away. Foundry's own default is 500. |
| Action HUD | Shows the floating action bar with the hotlist and the Attacks, Actions and Interrupts tables. See [Player Guide](Player-Guide#action-hud). |
| Automated Animations defaults | With the Automated Animations module, adds animations for CrawlSpace's weapons, attack skills and spells. See [Automation](Automation#animations). |
| Potion limit | Counts the skill and stat potions each crawler drinks, two of each, and asks the GM before a third. See [Character Sheet](Character-Sheet#skill-and-stat-potions). |

### Homebrew settings

The homebrew and house-rule settings sit behind one **Homebrew** button in CrawlSpace's settings. It opens the **CrawlSpace Homebrew** window, which lists the Homebrew settings from the table above and saves them like Foundry's own settings window. Setting names and values haven't changed.

![The CrawlSpace Homebrew window](images/GM-Guide/homebrew-settings.png)

House rules have their own page: [House Rules](House-Rules) covers Mana Recovery and Item Economy.

Each homebrew feature has its own switch:

| Setting | Off |
| --- | --- |
| Homebrew compendiums | Removes all six homebrew compendiums: Homebrew Skills, Spells and Items, Personal Space Upgrades, Personal Space Tables and Hobby Tables. Entries already on actors stay. Reloads the world. |
| Personal Spaces (homebrew by TallJustin) | Hides the Personal Space compendiums and types, and stops spaces changing rests, grinding and crafting. Existing spaces are kept. Reloads the world. See [[Personal Spaces]]. |
| Skill Creator (homebrew) | Removes the Skill Creator and the **Make skill** button on hobby cards. See [Skill Creator](#skill-creator). |
| Gear sets (homebrew) | Hides the Gear Set type, and no set bonuses apply. Existing sets are kept. Reloads the world. See [[Gear Sets]]. |
| Determine Value perks at ranks 1 and 5 (homebrew) | Players lose the inventory's **By value** sort and the item History tab. Items keep recording History. See [[Item Value]]. |

The Encounter Tuner and the Leaderboard & Population tools aren't homebrew, but each can be turned off too.

The crawler frames can be shown or hidden from the frame's own header, and the minimap from the token controls.
