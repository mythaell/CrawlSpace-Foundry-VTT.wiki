What changed in each release of the CrawlSpace system, newest first. Each entry covers the main additions and changes, not every fix.

## 0.9.9.60 (2026-12-25)
- **Tactics works by itself**: rolling the Tactics skill asks for Attack, Damage or Evade, and a success gives the whole party +1 to it until the combat ends (+2 on an Amazing Success, +3 on a Critical). Its Rank 5, 10 and 15 upgrades work too. See [Tactics](Combat#tactics).
- **Lajabless stats**: the +5 from each form now shows in the **Unenhanced** score, and Strength is halved or doubled in both the Unenhanced and Enhanced scores. Enhanced totals stay the same, and crawlers already in a form are updated when the GM loads the world. See [Lajabless day and night](Character-Sheet#lajabless-day-and-night).

## 0.9.9.59 (2026-12-24)
- **Base Stat Bonus rules** from a race, class or item now show in the **Unenhanced** score, not only the Enhanced one. Hover over the score to see how much comes from rules. See [the sidebar](Character-Sheet#sidebar).
- **Level-ups and stat potions no longer save that bonus for good.** Assigning stat points or drinking a stat potion used to add it to the crawler's own score each time. If a crawler or pet with a Base Stat Bonus did either, check its stats and type in the right score.
- **Lajabless day and night**: a button beside the race field swaps between the two forms, with their stat and Mana cost changes. Drag it to Foundry's hotbar to swap from there. See [Lajabless day and night](Character-Sheet#lajabless-day-and-night).
- **Hide the minimap** on a scene, for everyone: a new checkbox in the scene's configuration. See [The minimap](GM-Guide#the-minimap).
- **CrawlSpace Atlas 0.4.25**: when **Place mobs** or **Place traps** can't place anything, the message says what is missing and where to add it. Its minimap follows the new scene setting, so update it as well.

## 0.9.9.58 (2026-12-23)
- **One set of apply buttons**: damage and healing cards now have one row of buttons that acts on the **selected tokens**, like mob attack cards. Targets still decide who an attack rolls against. Failed-Evade extras and Shield Blocks still count for the right token. See [Applying damage and healing](Combat#applying-damage-and-healing).
- **Players:** you can only select tokens you own, so the GM applies your damage to mobs. For Heal Others, the ally's player selects their own token and clicks **Heal** on your card.
- **Heal only heals its caster**, whatever is selected or targeted. So does any healing spell or skill with a range of Self.
- **Potions, Clean Up damage, falling and vehicle explosions** also use the selected tokens. With none selected, they apply to the character the card is about.
- **The Falling tool** drops the selected tokens only.
- **Race and class benefits with a choice** fill your pick into all of their rules.
- **New module, CrawlSpace Bridge**: turns an official Dungeon Crawler Carl module you own into CrawlSpace entries in your world. See [CrawlSpace Bridge](CrawlSpace-Bridge).
- **New module, Point Mongo Homebrew**: over 1,800 pieces of free community homebrew that keep themselves up to date. See [Point Mongo Homebrew](Point-Mongo-Homebrew).
- **CrawlSpace Content**: 69 corrections to its entries. Update that module as well.

## 0.9.9.57 (2026-12-23)
- **Mana potions work for crawlers from the character builder**: a spellcaster's starting mana potions were plain Loot items, so using one didn't use it up or restore mana. New crawlers get real ones, and an existing crawler's turn into them the first time one is used. Any other Loot item with the same name as a consumable does the same. See [Mana potions](Character-Sheet#mana-potions).
- **Mana restored** on a consumable also takes **Full** and dice such as `1d4`, and tells you when it can't read what's typed.
- **Two more starting spells** in the character builder: Vine Porn and Mind Tickle (with the CrawlSpace Content module).
- **Manual sorting works in the Actors sidebar**, and in folders set to it. The list used to go back to name order.
- **Sort by level**: the GM's sort button in the Actors sidebar also sorts by level, lowest first. See [Sorting and folders](GM-Guide#sorting-and-folders).
- **Move to folder**: a GM button at the bottom of the Actors and Items sidebars moves many entries that aren't in a folder into one at once.

## 0.9.9.56 (2026-12-21)
- **New NPCs start neutral**: an NPC you make by hand has a neutral token, so it shows white on the minimap. Mobs still start hostile (red). NPCs already in your world keep their setting.
- **Book filter** in the [Compendium Browser](GM-Guide#compendium-browser): narrow a tab to the book its entries come from.
- **Debuffs by how bad the fail is**: a mob attack's debuff on a failed Evade can name the fail it needs, such as *Paralyzed (Major Fail)*. See [Evade results](Combat#evade-results).
- **No Extra Damage on Failed Evades**: a new rule that spares its owner the added damage of a Major or Critical Fail. See [the rule](Effects-and-Rules#no-extra-damage-on-failed-evades).
- **Health Bonus** can add the floor: use `F` in its value. See [Health Bonus](Effects-and-Rules#health-bonus).
- **Rank and Range rules** that list several skills or spells now work with names that have a comma in them.
- **Quests** imported with several scenes show each one under its own heading.
- **Marked foes**: a mark lasting *Until the start of your next Crawler Action Phase* now ends with the combat instead of carrying into the next one. By Rob (rtwarren).
- **CrawlSpace Atlas 0.4.24**: changing a scene's sight limit reaches players right away, and raising the Player view limit gives players back the zoom they had.
- Update the CrawlSpace Content module as well.

## 0.9.9.55 (2026-12-21)
- **Loot box cards are private**: opening loot boxes now whispers the GM one card listing everything opened, with a link to each item, and whispers each crawler's players their own crawler's loot. Each item has a line of its own, the same item from one box is one line (*Healing Potion ×5*), and no box opens empty.
- **Loot box animations** (optional module): with the new CrawlSpace Loot Boxes module, boxes open on screen one at a time, with the items popping out and flying to the crawler's token. Players' cards wait until their boxes finish. See [Loot box animations](GM-Guide#loot-box-animations).
- **Mana reward**: the Reward and Roll Check for a Reward rules can give **Mana**, up to max mana. Mana already above max (a temporary boost) is never lowered. By Rob (rtwarren).
- **Marked foe triggers**: **A foe you marked dies** and **A foe you marked survives** fire for the item whose condition is on the foe, whoever dealt the killing blow. See [Triggers](Effects-and-Rules#triggers). By Rob (rtwarren).
- **New duration**: *Until the start of your next Crawler Action Phase*. By Rob (rtwarren).
- **Mana Recovery house rule**: Meditation now rounds its mana up and never lowers mana above max. By Rob (rtwarren).
- Update the CrawlSpace Content module as well.

## 0.9.9.54 (2026-12-19)
- **Loot chests**: a new actor type that is only an inventory and Gold, placed on a map. Lock and unlock it from its token HUD. While unlocked, players loot it like a body. Each item can be **persistent** (taking it gives a copy), **locked**, or seen only by chosen crawlers, and the GM can hand items out from it. See [Loot chests](GM-Guide#loot-chests).
- **Drop items on tokens and sheets**: drop an item from the Items sidebar, a compendium, a journal or another inventory onto a token or anywhere on an actor's sheet to put it in that inventory. From another actor it moves; hold Ctrl to copy. Players can hand their own items to other crawlers this way.
- **Loot bag**: a small bag at the bottom of a dead body's token shows a player their crawler may loot it now. Only the killer's player sees it during first pick, and it's gone once the body is empty.
- **Reward multiplier**: a mob's inventory has **Reward ×** and **Applies to** (Gold, Junk or both) to multiply what it rolls when it dies. See [Mob gold and junk](GM-Guide#mob-gold-and-junk).
- **Mob attacks get rule bonuses**: Damage Bonus rules now add to mob attacks, and the new **Attack Bonus** rule raises to-hit for crawlers and mobs alike. Damage Bonus gains **All attacks** and **Only when** (below full health, or at half health or less). See [Attack Bonus](Effects-and-Rules#attack-bonus).
- **Health Slot Cap** rule: a single hit takes no more than a set number of health slots, for melee, ranged or all hits, unless it's an Amazing or Critical success. See [Health Slot Cap](Effects-and-Rules#health-slot-cap).
- **Goblins' Spunk works**: mob abilities the system knows now apply by themselves, starting with Spunk. See [Mob abilities that work by themselves](Effects-and-Rules#mob-abilities-that-work-by-themselves).
- Update the CrawlSpace Content module as well.

## 0.9.9.53 (2026-12-18)
- **Effects in an area**: an item's effect can apply **In area**, alongside On self and On target. It goes on the placed area, which stays put, and the tokens inside that it affects (**Friendly**, **Hostile (mobs)**, **Neutral** or **Everyone**) carry it until they leave. Set it by clicking the effect's tag on the item's Effects tab, or with the new **Applies** and **Affects** choices on the effect sheet. Make a smoke bomb with it: see [Areas and auras](Combat#areas-and-auras).
- **Confusing Fog** is now placed where you want it instead of riding on the caster, with no marker on the caster. It covers friendly tokens inside it and goes away when its effect's duration ends (2 rounds at Rank 1). Any placed area without a Duration of its own now lasts as long as its in-area effects.
- **Splash damage**: an area labeled Splash does half damage to tokens it reaches that the main area doesn't. Placing an item's area places its Splash on the same spot in one go.
- **Areas hit whole squares**: a token is in an area if the area covers any part of a square it stands in, not just its center. A token outside the area takes no area damage from it, and you're told so.
- **Area for weapons and consumables**: tick **Area** in the Damage block and an Area block (one area, no Rank tiers) appears, placed from the attack card. Any consumable whose **Type** mentions explosives, a bomb or a grenade now counts as an explosive, so it's thrown with a handling check.
- **Dark rule**: like the Light rule, but the token gives off darkness. See [Dark](Effects-and-Rules#dark).
- **Item details**: the Skill and Spell boxes have a search button beside their label, and their suggestion lists (and the Type list) now scroll. Drag a skill onto the Skill box to fill it in.
- **Cooldowns look like ability icons**: a running cooldown darkens the item's icon on the hotbar and in the sheet tables, with a clockwise sweep as it runs out. Hover it for the time left, shown without zero units (*1m 30s*). See [Seeing a cooldown](Effects-and-Rules#seeing-a-cooldown).
- Update the CrawlSpace Content module as well.

## 0.9.9.52 (2026-12-18)
- **Update copies** (GM): the ⋮ menu of every item sheet pushes that item to every item with the same name and kind on actors and unlinked tokens, after a confirm that lists them. Each copy keeps its own quantity, Rank, mark, equipped state, cooldown and other per-copy state. **It overwrites changes made to a copy on purpose.** See [Update copies](Macros-and-API#update-copies).

## 0.9.9.51 (2026-12-18)
- **Edit JSON** (advanced): the ⋮ menu of every actor and item sheet shows its data as JSON. Copy it, save it as a file, or paste or load another actor's or item's JSON and replace this one with it, keeping its id, folder and ownership. Works on items a crawler owns too. See [Edit JSON](Macros-and-API#edit-json).

## 0.9.9.50 (2026-12-18)
- **Ranges grow with Rank**: each Rank 5, 10 and 15 upgrade row on a skill or spell has a **Range** box that replaces its range from that Rank, like the Cooldown box. Skills now have a Range field as spells do.
- **Range rule**: a new rule adds feet to the range of the named skills or spells, or All, on top of their Rank's range. Touch, Self, Melee and other ranges without a distance stay as they are. See [Range](Effects-and-Rules#range).
- The spell table, item summary, expanded rows and Action HUD show the range in use. In the spell table a changed range shows in bold teal; click into it to edit the range as written.

## 0.9.9.49 (2026-12-18)
- **Taunt uses the Taunt skill**: a Taunt from an attack card or the Interrupt Actions rolls Taunt (CHA) against the mob's INT Difficulty, or CHA at Disadvantage without the skill. It reaches 30 ft, 60 ft from Rank 10, and asks before taunting a mob further away. An **Amazing** success takes one more of this round's attacks and a **Critical** two more, picked from a list. From **Rank 5** you get a free Evade against each attack you Taunted, with Advantage from Rank 15. See [Taunt and Catch](Combat#taunt-and-catch).
- **Taunted attacks move to the taunter's card**, showing the Taunt's result. The card they came off says *Taunted onto Jesse's card.* A failed Taunt leaves the attack where it was with a line saying so, and an ally can **Intervene** on it while a die could still make it a success.
- **Catcher** Ranks add +5 DR to a caught hit at Ranks 5, 10 and 15, and from Rank 15 its debuffs don't land on the catcher.
- **Trying Taunt or Catcher untrained** on the tutorial floors (1 to 3) puts the skill on the sheet at Rank 0, marked, to learn at upkeep like any untrained skill.
- **Dodge**: every Evade marks it until Rank 5, Evades against ranged attacks have Advantage from Rank 10, and from Rank 15 Evading uses no Action.
- **Roll free Evades**: on an attack card, while a crawler has free Evades (Disadvantaged or Taunted attacks), the answer-all button rolls just those first. Then **Evade all** covers every other attack, plus failed free Evades rolled again.
- **Click for the dice**: click a result or damage total on an attack card to show that roll on the card, and click again to hide it. Taunt checks and Intervene dice now stay on the card too, like Evades and damage.
- **Pets, mounts and minions** have an **Evade** on their sheet and in the Action HUD, in or out of combat, and recover health and debuffs when their crawler rests. See [Resting](Pets-Mounts-and-Minions#resting).
- **One declare window**: a mob's attack from its sheet, the hotbar or the Action HUD declares straight away on the targeted crawlers, or opens **Declare selected mobs** with that attack picked when nothing is targeted or other mobs are selected. The old single-mob dialog is gone. Targeted crawlers who aren't in the combat yet join it when attacked.
- A failed Evade's extra damage (Major and Critical Fails) is applied from the attack card again.
- **Loot boxes** set to **Roll Gold when opened** roll their tier's standard Gold and add it to the crawler. See [Loot boxes](GM-Guide#loot-boxes).
- **Revive Selected Mobs**: a GM macro (in the GM Macros compendium, or `game.crawlspace.reviveSelected()`) brings the selected dead mobs back to 1 health slot.
- Soul Collector's old killing-blow checkbox is gone from the item details; its Rank rules handle it.
- Update the CrawlSpace Content module as well.

## 0.9.9.48 (2026-12-17)
- **Stats tab**: crawlers quietly keep count as they play: encounters, mobs killed and killing blows (Undo takes a killing blow back), damage dealt and taken, healing, times Dying and deaths, potions, scrolls, loot boxes, gold gained, the deepest floor, rolls by result, answers to attacks, and how often each skill and spell was used. Nothing goes to chat. Pets, mounts and minions keep the same numbers under their Notes tab. The GM can reset them, and macros can read them with `game.crawlspace.stats`. See [Stats](Character-Sheet#stats).
- The crawler sheet's Floor and Level boxes keep their width again beside the Level up and grinding hours buttons; only the Name box shrinks.

## 0.9.9.47 (2026-12-17)
- **Damage effects fixed**: Aiming adds its damage (1d4, one more 1d4 at Ranks 5, 10 and 15). Skullcracker, Iron Punch and Toss get their Rank upgrades' damage, and copies your crawlers already have pick it up when the GM loads the world. Update the CrawlSpace Content module as well.
- **Debuffs on a hit**: a damage effect skill can give debuffs to the targets it hits, with a list for each Rank tier. The attack card shows a button on each target hit. Dirty Fighting gives Woozy, then The Taint, Blinded and Minor Injury as it ranks up; Skullcracker gives Stunned and Blood Trail, and Iron Punch Stunned. See [Debuffs on a hit](Damage-Formulas#debuffs-on-a-hit).
- **Soul Collector** is automatic: from Rank 5, a killing blow with it on a foe of at least half your level adds +1 to its damage, stacking up to its Rank. It lasts until a long rest, then 7 days from Rank 10, then until you leave the floor from Rank 15. Each kill restarts it.
- New rule options for kill bonuses like it: **Only against** a foe of at least half or all of your level, Apply Condition's **Stack up to** a number or the Rank, and **Always on** spell effects that work without casting. See [Limits and filters](Effects-and-Rules#limits-and-filters).
- **Bestiary art** after an update only checks that the mobs' portraits and tokens are still linked, instead of making every token again, and its window says so.

## 0.9.9.46 (2026-12-17)
- **Declare selected mobs**: target a crawler, select the mobs attacking it and click **Declare selected mobs** in the combat tracker (or run the **Declare Selected Mobs** macro from the new GM Macros compendium). Each mob gets an attack picker for every Action it has left, and their attacks go out on one card. The window stays open for the next crawler. See [Declare selected mobs](Combat#declare-selected-mobs).
- **One card per crawler**: attacks on the same crawlers share one card. **Evade all**, **Block all** and **Tank all** answer every attack at once, and a ranged mob's attack with a crawler beside it still gets its free Evade. Blade Clap, Catch, Taunt and Intervene stay on each attack, and a player doesn't see Catch or Taunt against their own crawler unless they have another crawler that could. Once every attack is answered, one **Roll damage** rolls them all, each attack shows its damage on its own line, and one row of buttons applies it to the selected tokens. Hover a result to see its dice. See [One card per crawler](Combat#one-card-per-crawler).
- **Cleaner chat**: **Attack card rolls only on the card** (on by default) keeps the card's defense and damage rolls out of the chat log; the card has a ★ for AI Favor rerolls. **Pop out attacks on my crawlers** opens the card in its own window for the targeted crawler's players, and **GM: pop out every attack card** (off by default) does it for the GM. **Scroll chat to new cards** can be turned off. See [Pop-outs and chat scrolling](Combat#pop-outs-and-chat-scrolling).
- **Actions always count**: a skill, spell, potion or scroll used from the sheet, the Action HUD or a macro uses an Action, and using the same attack twice uses two. Mobs get a free Step and Move a round; moving further spends an Action. **End Turn** marks a crawler done even with Actions left. See [Actions and movement](Combat#actions-and-movement).
- **Reach and cover**: ranged attacks and ranged spells have Disadvantage with a hostile within 5 ft, but melee spells and areas from the caster (Cones, Lines, Bursts, Emanations, auras) don't. A mob's ranged attack works the same way. See [Reach and cover](Combat#reach-and-cover).
- **Undo** strikes through the damage it undid.
- Debuff buttons on attack cards work: Lava Spit's **Burning** now gives the target Burned, and names like Poison, Fatigue or two debuffs at once are understood.
- **Noggin Nocker** costs its user 1 Health Bar slot on a hit until Rank 5, using the new **Until Rank** and **Lose Health Bar slots** rules. See [Reward](Effects-and-Rules#reward). Update the CrawlSpace Content module as well.
- **Torches**: a flame button on the token HUD lights or puts out a torch, and the HUD's two columns now line up. A lit torch burns on the game clock; when it runs out, one torch of the stack is used up (5 become 4) and the stack is unlit again. Lanterns shine while equipped. See [Torches and lanterns](Character-Sheet#torches-and-lanterns).
- Gear with a Light rule lights its owner's token while equipped. The Light rule's Range is only how far a movable orb can go.
- **Grinding Hours**: the hourglass beside Level on a crawler's sheet shows and edits its grinding hours. Saving hours that reach a level or a skill's Rank asks "Level up?" or "*Skill* advancement?". Any level-up, grinding included, levels the crawler's pets; pets never grind themselves, and their stat points wait for Floor 3. See [Grinding](GM-Guide#grinding).
- New crawlers' tokens have vision on to 60 ft, and existing crawlers with no vision set get it too.
- **Loot boxes**: anything a crawler can carry goes in a box, including crafting materials and tables. Item counts can be roll formulas such as `2d6+1`, rolled when the box is opened (at least 1). **Roll Gold when opened** leaves a box's Gold to be rolled then. The GM edits, adds or removes a crawler's sealed boxes from the **Loot boxes** count on its Inventory tab. See [Loot boxes](GM-Guide#loot-boxes).
- **Readable generated loot**: generated items describe what they do in headed blocks (Benefits, Unique Power, On-Use Ability, Skill and Spell Description) instead of the table rolls, and get an icon of their own object. GM notes and the rolls are kept for the GM only. Existing items are updated when the GM loads the world. See [Loot boxes](GM-Guide#loot-boxes).
- The [Compendium Browser](GM-Guide#compendium-browser) lists the world's own items, skills, spells and mobs too, marked **World**.

## 0.9.9.45 (2026-12-15)
- **Mobs carry gold**: a mob's sheet has a **Gold** field just above its Items. Enter an amount and that's the Gold its body carries. Leave it blank and it's rolled for the mob's Floor when it dies: none on Floor 1, then more and bigger dice each floor, up to 9d12 from Floor 18. Every dead mob also carries 1d6 **Misc. Junk**. It rolls once per death, Undo on the killing damage card takes it back, and both are looted like the rest of the body. See [Mob gold and junk](GM-Guide#mob-gold-and-junk).
- **Looting after combat**: a body that falls during a combat stays the killer's to loot until the combat ends. The **Killer's head start** starts then, not at the kill. See [Looting the dead](Player-Guide#looting-the-dead).
- A killer who logs off with a body's loot window open now lets everyone else loot it, as it was meant to.

## 0.9.9.44 (2026-12-15)
- **Looting the dead**: a player double-clicks a dead mob, NPC or crawler they don't own to open its loot window, with its whole inventory (equipped or not) and a crawler's Gold. With **Killer loots first** on (the default), the crawler who made the kill picks first: everyone else may loot once they close the window, or once the **Killer's head start** (60 seconds by default) runs out. A body the GM marks dead with no killing blow is open to everyone at once. See [Looting the dead](Player-Guide#looting-the-dead) and [for the GM](GM-Guide#looting-the-dead).
- **Crawler Awards for several crawlers at once**: tick the crawlers to award, or drop one on the window. Each gets the same AI Favor and Popularity change and achievement, and either copies of one box or a different box each (rolled apart, or a prepared box per crawler). Each crawler gets their own award card and Undo. See [Crawler Awards](GM-Guide#crawler-awards).
- **Boss kills offer Crawler Awards**: when a boss falls, you're asked whether to open Crawler Awards for the killer's party, and the boss's level card has a **Crawler Awards** button. A boss killed again still asks, without more stars or levels. Undoing the kill removes the card and closes the question.
- **Crawler Examine and Party Examine**: two new choices in a crawler's ownership window let players look at a crawler that isn't theirs. Crawler Examine shows its name, crawler number, level, race, class and kills; Party Examine shows its party screen card with the gear it wears. Neither shows the biography, achievements, backstory or the rest of the inventory. See [Who sees a crawler's sheet](Character-Sheet#who-sees-a-crawlers-sheet).
- **New achievement sound** and **New quest sound** settings, silent until you pick a file. They play only for the players of the crawlers who get the achievement or quest. See [Boss Battles](Boss-Battles).
- Crawler Awards keeps its scroll position when you reroll loot or change a field, and its checkboxes sit beside their labels.

## 0.9.9.43 (2026-12-12)
- **Party Upkeep** groups its buttons into labelled boxes: **Rest**, **Character Management** and **Loot Management**. See [Party Upkeep](GM-Guide#party-upkeep).
- **Open Loot Boxes** replaces Enter Safe Room. It opens the checked crawlers' sealed loot boxes and nothing else. Safe-room advancement is still in **Time & Timers**.
- **End Session** is now **Skill Advancement (Mid-Floor)**. It works as before.
- Various bug fixes.

## 0.9.9.42 (2026-12-12)
- **Mob attack animations show misses**: crawlers who evade a mob's attack see it miss, and an attack every crawler avoided plays as soon as the last one answers, with no damage roll. A Shield Block or Blade Clap plays as a hit. A Catch or Taunt moves the animation to the crawler who took the attack. Crawlers' own attacks show their misses too. See [Animations](Automation#animations).
- **Catch, Taunt and Intervene** find the helping crawler from the selected token, or from a player's character when its token isn't linked. A helper who isn't in the combat gets a warning saying so: add their token to the Combat Tracker.

## 0.9.9.41 (2026-12-12)
- **Potion limit**: the crawler's Inventory tab counts the skill potions and stat potions they've drunk, two of each. A third of either kind asks the GM to Allow or Refuse; refused, the potion isn't drunk. Earth Hobby Potions never count. Turn it off with the **Potion limit** setting. See [Skill and stat potions](Character-Sheet#skill-and-stat-potions).
- **Skill and stat potions raise what they name**: a new skill potion asks which skill it raises: one skill, a choice of several when drunk, any skill chosen when drunk, a random skill, or a random skill the crawler already has. A stat potion asks for its stat. Drinking one raises the Rank (up to 15) or the stat, and a crawler without the skill learns it. A potion set to one skill or stat is named after it: "+2 Skill Potion of Lockpicking".
- **Mob attack animations**: with Automated Animations, a mob's attacks play by name as weapons do. Each attack row on the mob sheet has a button to set its own animation. The animation plays when the GM rolls the attack's damage, as a miss on the crawlers who avoided it. See [Animations](Automation#animations).
- **Monk's Little Details**: with its labelled token HUD, status names wrap to two lines instead of being cut off, the panel holds every status, Foundry's white icons stay visible, and **Clear All** works. See [Monk's Little Details](GM-Guide#monks-little-details).
- The content pack's "+1 Skill Potion" is a consumable, so **Use** drinks it. Update the CrawlSpace Content module as well.
- Potion Sickness has an icon.

## 0.9.9.40 (2026-12-11)
- **Multiple parties**: every party now has its own crawler frames, party screen and party chat. Players see only their own party's. The GM switches the party shown with the switch in the crawler frames' header. See [Parties](GM-Guide#parties).
- **Viewers**: in the Parties window, a player with no character (a stream's audience, say) can watch a party. They see its crawler frames, its party chat and what its crawlers see on the canvas, with no rights to their sheets. **Viewers see private chats** (off by default) also lets them read the party's other chats. See [Viewers](GM-Guide#viewers).
- **Sorting sheet tables**: click a column header on a sheet's tables to sort A–Z, again for Z–A, and again for your own order. Drag rows to set your own order; dragging in a sorted table keeps the order shown. See [Sorting tables](Character-Sheet#sorting-tables).
- **Shift+Space** opens the [Compendium Browser](GM-Guide#compendium-browser). Change the key under Configure Controls.
- The Compendium sidebar's search matches parts of words, as the Compendium Browser does.
- The Bestiary lists a mob printed twice in the books once, using the entry with art. A mob imported from the compendium shows the entry's art instead of a placeholder. Update the CrawlSpace Bestiary module to 1.3.3 as well.
- A player with no character no longer sees every chat in the Chat Log.

## 0.9.9.39 (2026-12-09)
- **Surprise Round**: the combat tracker's **Surprise Round** button gives crawlers who caught the mobs unaware a round of their own before round 1, with one Action each, straight to the Crawler Action Phase. The mobs don't act. See [Surprise Round](Combat#surprise-round).
- **Helping in combat**: **Intervene** adds 1d6 to an ally's failed roll for an Interrupt, when it could still turn the Fail into a Success. **Catch** and **Taunt** take an attack meant for an ally. **Call a Play** gives an ally a bonus for their next Check, which goes to the damage if they didn't need it. Outside combat, **Help** adds 1d6 (1d2 without Ranks) before a check. See [Helping each other](Combat#helping-each-other).
- **Evade results**: a Major Fail Evade adds the Floor to the damage and a Critical Fail doubles it, each leaving an Injury after combat. An Amazing or Critical Evade gives Advantage on the next Attack against that mob. A second Minor or Major Injury becomes Long-Term. See [Evade results](Combat#evade-results).
- **Debuff damage** ignores DR, and a debuff that would drop a crawler to 0% allows a Con save against 10 + Floor.
- **PvP mode** (CarlRPG controls): crawler-against-crawler fights with initiative each round (d20 + DEX), one Action plus an Evade, and Evades rolled against the attack's total. See [PvP mode](Combat#pvp-mode).
- **Table Tools** (CarlRPG controls, GM): call for a check from the party, including **Party Checks** and **Escalating Checks**; falling damage; travel pace and hours; and level awards for Boss kills, crawler kills and quests. See [Table Tools](GM-Guide#table-tools).
- **Standard buffs** beside the debuffs on the token HUD and in the Buffs & Conditions compendium, each Internal or External, with a warning past the **Rule of Three**. See [Standard buffs](Effects-and-Rules#standard-buffs).
- **Die Size** rule: an effect can raise or lower the dice on damage, healing, Intervene, Call a Play, Help, a named skill, spell or weapon, or only the item it's on. See [Die Size](Effects-and-Rules#die-size).
- More Core Rulebook rules: Near Misses, no retry after a Major or Critical Fail, Potion Sickness, Ranged attacks within 5 ft at Disadvantage, Hide in Shadows makes you Invisible, Burned and Held have Extinguish and Escape buttons, First Aid heals more on better successes and stops Blood Trail, the lifting limit (STR × 15 lb), tomes of unknown Rank, and Ranks past 15 working from the Sixth Floor.
- **Hide Difficulties from players** (setting, on by default): players see results and Near Misses but not the Difficulty.
- Items added from the Compendium Browser or dropped on a sheet join a matching stack (potions, ammo, materials, loot, empty loot boxes) instead of becoming a new item.
- Escape Artist and Escape Plan no longer have each other's descriptions and upgrades.
- Chat card target names stay on one line, and the combat tracker's phase buttons wrap instead of being cut off.

## 0.9.9.38 (2026-12-09)
- **AI Favor**: skills and spells have an **AI Favor** rating (shown on their sheet rows and set on the item sheet). A crawler who uses one in more than half the rounds of a combat of 3 rounds or more earns its AI Favor when the combat ends. A crawler can spend AI Favor to **reroll** a d20 roll (right-click the chat card) or to buy an **extra Action** in a round. Chosen Humans gain AI Favor when they level up. See [AI Favor](Combat#ai-favor).
- **Merchant sheet**: a merchant NPC now opens on its own sheet with the shop first, replacing the Shop window. The gear opens **Merchant settings**, and a merchant can carry a few of its goods as loot. See [Merchants](House-Rules#merchants).
- **Bopca Protectors**: a merchant can be a safe room's Bopca, with a restaurant from the new **Safe Room Tables** compendium (250 Bopca names, 250 restaurants), a matching food and drink menu, rooms, and Personal Spaces from the fourth floor. See [Bopca Protectors](House-Rules#bopca-protectors).
- **Bestiary portraits and tokens**: with the CrawlSpace Bestiary module active, the Game Content mobs take the bestiary's portraits and get tokens made by the token maker, on their own the first time. The Bestiary's cards also have an **Import** button. See [Bestiary](GM-Guide#bestiary).
- **Token maker**: the creature is cut from its background on its own, Auto-select also pops out arms and claws hanging down beside the ring, and the Reveal and Erase brush has a size, softness, undo and redo, and a zoomed view for fine edges. See [Making a token](Player-Guide#making-a-token).
- **Randomize everything** in the character builder fills every step with valid choices and goes straight to the recap. See [Making a crawler](Player-Guide#making-a-crawler).

## 0.9.9.37 (2026-12-09)
- **New license**: CrawlSpace is now under the **CrawlSpace Community License**, a free-use, source-available license, for the whole codebase. It's still free for you, your group and your community, including Game Masters who run paid games. You may change it for your own use and send contributions. Redistributing it, using it in a commercial product, and selling or sharing modified versions need permission. See [License](Home#license).
- Earlier versions are no longer offered for download.
- In Atlas journals, the **Browse** button on mob, boss, NPC, trap, item, reward and achievement lists opens the [Compendium Browser](GM-Guide#compendium-browser) on the matching tab. Its **Add** button puts the entry on the list.
- Linked entries in the Add Quarter window, the Neighborhood Builder and the borough, city, province, country and floor journals are easier to read.

## 0.9.9.36 (2026-12-08)
- **Action economy tracker**: each combatant's Actions, Interrupts, Steps and Moves are counted every round. The movement ruler shows yellow for a Step, green for a Move, and red for movement that can't be afforded. Nothing is blocked. See [Actions and movement](Combat#actions-and-movement).
- **Size rule**: attacks against a target 4 or more size classes larger roll with Advantage, and against one 4 or more smaller with Disadvantage. Mob attacks move the Difficulty by 5 instead. A big attacker's Disadvantaged melee hit adds its size to the damage. The number of classes is a setting. See [Size](Combat#size).
- Combat phases mark combatants done on their own, so Auto-advance moves on when everyone has finished.
- Declaration cards label a **Free Evade**, and an attack that every target avoided counts as resolved without a damage roll.
- Neighborhood journals have **Generate neighborhood map**, **Adopt a scene** and **Edit map** buttons (with CrawlSpace Atlas).
- The Grinding window can clear CrawlSpace Atlas grinding zones.
- The build no longer shows three warnings (thanks, BoomerET).

## 0.9.9.35 (2026-12-07)
- **Loot Box Manager** (Configure Settings → Loot, or **Edit loot tables** in Crawler Awards): choose the loot system every box uses, Default, Homebrew or any number of your own Custom systems, and edit what each box kind and tier holds. Includes Quick Settings, a box editor, Bulk Edit, a Loot Simulator and import/export. See [Loot Box Manager](GM-Guide#loot-box-manager).
- Auto-loot and boxes awarded without contents roll the active loot system.
- The Homebrew window's **Reward tables for loot boxes** switch is replaced by the Homebrew loot system. Worlds that had it on start on Homebrew, and worlds that had it off start on Default.

## 0.9.9.34 (2026-12-07)
- Character imports take every skill, spell, item, ability, background, race and class from the compendiums first, with the crawler's own Ranks, notes and quantities on top. Only what matches nothing is built from the file. See [Importing from CrawlSpace](Importing-from-CrawlSpace#how-entries-are-matched).
- Backgrounds named in skill notes are added and their skills marked as theirs.
- Race and class bonuses are no longer counted twice.
- Imports add Unarmed Combat (Rank 3) and Heal when a backup lacks them.
- A human below floor 3 keeps "Human" as plain text.
- The app's empty rows no longer import.
- Imports of app characters with abilities no longer fail.

## 0.9.9.33 (2026-12-07)
- **Compendium Browser**: search every compendium with filters, then add entries to the sheet or window that opened it. Every "Add from database" and search button opens it on the matching tab, and drop zones that had no button now have one. See [Compendium Browser](GM-Guide#compendium-browser).
- Race, class and background **Browse** buttons open the Compendium Browser.
- New **Condition** item type for custom buffs and debuffs; dropping one on an actor gives the condition.

## 0.9.9.32 (2026-12-06)
- The Homebrew settings window scrolls, so every setting can be reached, and its Save button stays in view.

## 0.9.9.31 (2026-12-06)
- **House rule: Item Economy** (by flamepulse): item prices, merchants with a Shop window, Negotiation haggling, and paid services. See [House Rules](House-Rules#item-economy).
- Red daggers count hunter and tourist kills. Kills now count themselves when a crawler (or its pet or minion) lands the killing blow, and Undo takes them back.
- Bombs are thrown with Throwing, can place an area, ask about a handling check on each throw, and have a **Handle** button.
- **Infinite** ammunition, shown as ∞.
- Table upgrade items install an upgrade on one of the crawler's crafting tables.
- Spell scroll hover cards show the spell the scroll holds.
- Grinding: each player picks their own crawler's skills.
- The Time window's time skip comes first and applies to the party.
- A CrawlSpace section in the Settings sidebar links to the wiki, the Discord and the Patreon.
- Crawler frames no longer jump while dragged; typing a party name or title is no longer wiped.

## 0.9.9.30 (2026-12-03)
- A **Homebrew** button in the settings opens one window for every homebrew and house-rule setting.
- Puddle Jumper teleports play a vanish and appear animation (with Sequencer and JB2A).
- New blank crawlers start with Unarmed Combat at Rank 3 and Heal on the hotlist.

## 0.9.9.29 (2026-12-03)
- **House rule: Mana Recovery** (by Taldak, coded by Rob): Calm Hours restore 20% of max mana, Combat Recovery at Clean Up, and a Meditate action. See [House Rules](House-Rules#mana-recovery).
- Optional: calm hours that pass on the clock ask the GM about Hourly Recovery.

## 0.9.9.28 (2026-12-02)
- **Chat Log**: a messenger window for character-to-character chat. Private chats, party chats and quest chats, with an unread blink and a corner preview. See [Chat Log](Player-Guide#chat-log).
- **Bump Fists** adds contacts; action items can be given the Bump Fists behavior.
- A multiplier written as a damage part (`×2`, `*2`) multiplies the total; a formula that can't be read names itself in the warning.
- Damage effect skills made before their compendium entry gained rules pick those rules up when the world loads.

## 0.9.9.27 (2026-12-02)
- Mob and boss attacks declare against targeted crawlers without opening the dialog.

## 0.9.9.26 (2026-12-02)
- Puddle Jumper places with a token preview, takes up to three willing allies, and lands everyone on the nearest free spaces.
- Sheet rows don't repeat Rank upgrades already written into the description.
- Action HUD fixes.

## 0.9.9.25 (2026-12-02)
- Action HUD hotkeys: Shift+1 to Shift+0 use the hotlist (rebindable).

## 0.9.9.24 (2026-12-02)
- **Action HUD**: a floating bar with your hotlist and Attacks, Actions and Interrupts buttons. See [Action HUD](Player-Guide#action-hud).
- Pop out any chat card from its right-click menu.
- Torch's light orb trails its caster and can be locked in place.

## 0.9.9.23 (2026-12-02)
- Torch places a light orb with a range line; owners and the GM can move it.
- Tooltips show after 0.6 seconds and hide after 0.25.
- Using the last of a consumable removes it.

## 0.9.9.22 (2026-12-02)
- Actions tab redesign: one row of 10 hotlist buttons with live cooldown overlays, a pop-out hotlist window, and hotlist buttons on the Inventory, Skills and Spells tabs.
- Blank tomes ask for their spell and Rank when added; "Tome of ..." finds the spell by name.
- Rank upgrades are written at the end of skill and spell descriptions.
- Mobs and bosses have a race; a Changeling touching one learns it.
- Torch casts give the Light condition and a light orb.

## 0.9.9.21 (2026-12-01)
- Tomes teach their spell: using one adds the spell to the crawler's spells at the tome's Rank, and the tome is used up.

## 0.9.9.20 (2026-12-01)
- A blank scroll asks which spell it holds when it's added.
- Skills at Rank 0 roll at Disadvantage.
- New **On use** trigger for rules.
- Sheet fixes.

## 0.9.9.19 (2026-12-01)
- Scrolls cast their spell for no Mana and are used up; generated scrolls carry their spell.
- On-use abilities on weapons and equipment, behind a **Has on-use abilities** box.
- Hotlisted weapons swap into your hands as part of an attack.
- Consumables run Reduce Condition from their own effects.
- The achievement list shows each reward.

## 0.9.9.18 (2026-12-01)
- **Reduce Condition** rule: takes stacks off a condition (an Antidote).
- Inherent attack spells roll with their own stat and Rank.

## 0.9.9.17 (2026-11-30)
- Shift-hover cards show a mob's or boss's level.

## 0.9.9.15 and 0.9.9.16 (2026-11-30)
- The character builder's Combat step offers attack skills and spells made in your world.
- The Skill Creator makes spells.
- Starting spells cost at most 4 Mana.
- A setting hides the builder's homebrew choices.

## 0.9.9.10 to 0.9.9.14 (2026-11-30)
- Pets, mounts and minions reworked: roles, attitude, taming, guiding, levels from the floor, and commands.
- A Pets, Mounts & Minions compendium.
- Clockwork Triplicate copies, which explode when the spell ends or they drop to 0 Health.
- Stat-opposed checks against a target's Difficulty.

## 0.9.9.4 to 0.9.9.9 (2026-11-29)
- Race and class benefits can carry rules: choices, kill triggers, rewards and stat choices.
- **Adopt a race or class** rule, for shapeshifting and borrowed classes.
- Subraces as a pick-one choice, and race and class selection with a preview.
- Homebrew import format for races, classes, skills and spells with rules.
- A GM To Do list.

## 0.9.9.1 to 0.9.9.3 (2026-11-29)
- Undo reverses a whole damage or healing action; healing clears dead and dying.
- One Damage/Healing block on sheets; the Area block shows only when Area is ticked.
- Areas take one size per shape; special ammunition can have areas and its own triggers.
- Achievements on the Biography tab, and stack counts on tokens.

## 0.9.8.50 (2026-11-28)
- Spell cast options: other ways to cast a spell for more or less Mana.
- Damage types that change by Rank.
- Achievements linked to the loot box they reward, and a loot box contents editor.
- Ammunition item type, and Create Item types in groups.

## 0.9.8.45 to 0.9.8.49 (2026-11-24)
- Personal Space training rooms, meals, showers and crafting upgrades.
- Automated Animations support, with default animations for compendium weapons, skills and spells.
- Once-a-day uses follow the game clock.
- Tooltips wait a moment before showing.

## 0.9.8.42 to 0.9.8.44 (2026-11-24)
- Damage effects can multiply the dice or the total, scale with Rank, and switch on when a target's health is low enough.
- Rank 5/10/15 cooldown upgrades.
- Token effect icons sit in an arc around the token.

## 0.9.8.40 and 0.9.8.41 (2026-11-23)
- Gear sets, item gold values and Determine Value.
- Bigger minimap stars, and homebrew credits.

## 0.9.8.38 and 0.9.8.39 (2026-11-23)
- The CarlRPG toolbar group gathers CrawlSpace's windows in one place.
- Party Upkeep lists crawlers by party and takes dropped crawlers.
- Crafting fixes for recipes on crawler copies.

## 0.9.8.34 to 0.9.8.37 (2026-11-22)
- **Crafting**: recipes, the crafting window, GM approval and experiments.
- Party leader and titles.
- Skill Creator, reward-table loot boxes, leaderboard and population, day length, the Encounter Tuner, elites and mob kinds.
- **Personal Spaces**, including conjoined spaces.

## 0.9.8.29 to 0.9.8.33 (2026-11-19)
- **Party screen**: an Overview of the party and a Quests tab.
- The bestiary lists a changed book mob as homebrew beside the original.
- Hotbar drops make players their own macros.

## 0.9.8.28 (2026-11-18)
- **Bestiary** built into the system: portrait cards with stat blocks, editing, and dragging onto the scene.

## 0.9.8.24 to 0.9.8.27 (2026-11-18)
- The character builder keeps the typed name and offers only backgrounds in your game.
- Homebrew compendiums gain 72 backgrounds and the starting skills.

## 0.9.8.20 to 0.9.8.23 (2026-11-17)
- Conditions, mob Advantage, vehicles and races, journal maps, and settings in boxes.
- Mobs can be marked as crawlers and join a party.
- Followers keep their crawler; compendium buffs get their rules.
- Rests post one card for the whole party.

## 0.9.8.15 to 0.9.8.19 (2026-11-16)
- **Boss battles**: the VS. splash with headshots and a sound bite, starting on its own with a boss combat.
- The boss health bar.
- Parties, and the headshot maker.
- Kills: skulls and stars on the crawler frames.

## 0.9.8.12 to 0.9.8.14 (2026-11-15)
- Neighborhood and borough journals, and Atlas Maps for every tier up to floors.
- Builder weapons attack; Attack-check spells roll damage.

## 0.9.8.6 to 0.9.8.11 (2026-11-14)
- The minimap.
- Players see the whole party in the crawler frames.
- Settings to turn off upkeep automation and the homebrew compendiums.
- Creature tokens take their size from the creature.

## 0.9.8 to 0.9.8.5 (2026-11-12)
- Equipment slots.
- The token maker.
- Mob attacks declare in combat.
- Core Foundry icons for skills, spells and items.

## 0.9.7 (2026-11-11)
- MIT license, and a README pointing to this wiki.

## 0.9.6 (2026-11-08)
First release:
- The CrawlSpace game system for Foundry VTT V14: crawler, mob and follower sheets, chat cards and the five-phase combat.
- Effects and rules, auras and area templates, triggered rules and cooldowns.
- Timers, upkeep, grinding and crawler awards.
- The character builder, and race, class, mob and background builders.
- Crawler frames, the hotlist and Actions tables, broken items and shield wear.
- Importing CrawlSpace account exports and party backups.

## CrawlSpace Atlas

### 0.4.24 (2026-12-21)
- Changing a scene's **sight limit** reaches players right away. Before, a player kept the old limit until their vision refreshed.
- Raising the **Player view limit** gives players back the zoom they had before it was lowered, unless they've zoomed since.

### 0.4.22 (2026-12-09)
- Under the **CrawlSpace Community License**, like the system. See [License](Home#license).
- Dragging inside a zone with the Zone, Trap or Landmark tool draws a new zone there instead of moving the old one. Alt-drag a selected zone to move it, or move it with Select. See [The Atlas editor](CrawlSpace-Atlas#the-atlas-editor).
- The Rooms panel keeps its place when you edit a room's description, instead of jumping back to the top.

### 0.4.21 (2026-12-08)
- **Rooms panel** in the editor: numbered rooms, each with a type, a description and its contents. A GM-only Room Key page goes in the neighborhood journal. See [Rooms](CrawlSpace-Atlas#rooms).
- **Configure Rooms**: choose rooms by number and set weights for each room type. Also sets the boss room, safe rooms per quarter, guilds, and stairs (beside the boss or at random). Settings can differ per quarter, with preview, shuffle and undo.
- **Place mobs** fills mob rooms, puts the boss in the boss room, and puts NPCs in NPC rooms.
- **Place traps** from the journal's traps, with sizes and weights.
- **Grinding zones**, cleared fully or partly from the system's Grinding window.
- New landmarks: **dumpster**, **salvage**, **point of interest** and **loot** places, searched with the system's checks.
- Neighborhood journals can generate, adopt and edit their map.
- The editor's tool strip folds out with tool names, and the tool panel is beside it on the left.
- The editor follows Foundry's light or dark theme.

### 0.4.20 (2026-12-07)
- **Adopt your own maps**: any square-grid scene with its own image and Foundry walls becomes an Atlas map. Rooms and corridors are worked out from the walls, and it gets the minimap, senses, zones, traps, landmarks, the Neighborhood Map item and a place on borough maps. See [Adopting your own maps](CrawlSpace-Atlas#adopting-your-own-maps).
- **Place mobs** fills rooms drawn in the Atlas editor, and no longer uses rooms that were deleted.
- **Mix different mobs in each room** picks each mob separately from the quarter's list.
- Big mobs take squares of their own size inside the room, so they no longer overlap or cross walls.
- Zooming in the Atlas editor no longer leaves trails.

### 0.4.19 (2026-12-02)
- Find Trap no longer interrupts teleports.
