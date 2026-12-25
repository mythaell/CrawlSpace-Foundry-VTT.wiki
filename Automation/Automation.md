CrawlSpace automates most of the bookkeeping in the rules: phases, damage, conditions, time, upkeep, loot and followers. This page lists what runs on its own, what sets it off, and how to turn it off or do it by hand. Each row links to the page with the details.

## Before you start

- **A GM must be logged in** for most automation. Players' clients send their changes (damage to tokens they don't own, triggers, conditions, party titles) to the active GM's client, which makes them.
- **Two switches cover a lot.** **Automate upkeep** (on by default) lets rests, advancement and level-ups apply themselves. The homebrew switches turn whole homebrew features off. Both are in the [system settings](GM-Guide#settings).
- **Anything automated can be changed by hand.** Effects can be switched off on the Effects tab, health slots clicked, and conditions dragged on or off.

## Combat

| What happens by itself | When | Turn off, or do by hand | More |
| --- | --- | --- | --- |
| The tracker moves through the five phases instead of initiative, and posts a card for each | **Next turn** | The GM can click a phase to jump to it | [Combat](Combat#the-five-phases) |
| The next phase starts once the acting side is done | Everyone on that side clicks **Done for this phase** | **Auto-advance combat phases** | [Combat](Combat#auto-advance) |
| Mob Advantage and Disadvantage are worked out from the mob's effects and each target's conditions | Declaring a mob attack | **Mob Advantage** in the dialog: Normal, Advantage or Disadvantage | [Combat](Combat#mob-advantage-and-disadvantage) |
| A mob's actions a round: one per crawler in the encounter for bosses, gods and Elites | Each round | — | [GM Guide](GM-Guide#mobs-bosses-and-npcs) |
| Hit or miss per target, with Evade, Advantage and to hit counted | An attack card | — | [Combat](Combat#crawler-attacks) |
| Damage goes through shields, Shield Block, DR, damage types, resistances and immunities, then removes health slots | **Apply ×½ / ×1 / ×2** | Click health slots by hand | [Combat](Combat#what-happens-when-damage-is-applied) |
| A failed Shield Block wears the shield (1 DR on a Major Fail, 2 on a Critical Fail); a shield at 0 DR breaks | Shield Block | Repair it | [Combat](Combat#mob-declarations) |
| Dying at 0, Dead and the tracker's defeated mark; kills counted for skulls and daggers (the attacker's crawler, or a pet's or minion's master) and stars (that crawler's whole party) | Damage applied | **Undo** on the card; the Kills window | [Combat](Combat#what-happens-when-damage-is-applied) |
| **Undo** reverses the whole action: health, conditions, dying and dead, kills and the defeated mark | **Undo** on a damage or healing card | — | [Combat](Combat#what-happens-when-damage-is-applied) |
| Healing above 0 clears Dead and Dying | Healing applied | — | [Damage Formulas](Damage-Formulas#healing) |
| Clean Up damage, regeneration, duration ticks and expired effects | Clean Up phase | Remove the effect | [Combat](Combat#clean-up) |
| The world clock moves 10 seconds a round, and stops otherwise | Each round | — | [Combat](Combat#time-in-combat) |
| Opposed checks compare the roll with each target's 10 + stat modifier + floor | Using an opposed skill or spell on targets | — | [Combat](Combat#opposed-checks) |
| Auras give and take their conditions as tokens move in and out | Moving tokens | Delete the aura's region or marker | [Combat](Combat#areas-and-auras) |
| Boss battle splash, then a boss health bar | The GM starts a combat with a visible boss | **Boss battle when a boss encounter starts**; **Boss health bar** | [Boss Battles](Boss-Battles) |

## Rolls, skills and spells

| What happens by itself | When | Turn off, or do by hand | More |
| --- | --- | --- | --- |
| Mana is spent, and a spell you can't afford doesn't cast | Casting | — | [Character Sheet](Character-Sheet#skills-and-spells) |
| A spell with cast options asks which to use | Casting, once an option is open at your Rank | **Spell cast options**: chat card or popup | [Character Sheet](Character-Sheet#skills-and-spells) |
| A spell's "On self" effects go on the caster, timed by its duration | Casting | Turn the effect off on the Effects tab | [Effects and Rules](Effects-and-Rules#where-effects-come-from) |
| Cooldowns start, and shrink at Rank 5, 10 and 15 | Using the skill or spell | **Reset** on the Actions tab | [Effects and Rules](Effects-and-Rules#cooldowns) |
| A successful use marks a skill or spell for advancement; any use of a Rank 0 skill does | Rolling | — | [Character Sheet](Character-Sheet#skills-and-spells) |
| Rank 0 skills roll with Disadvantage | Rolling | — | [Character Sheet](Character-Sheet#skills-and-spells) |
| Ranged attacks and ranged spells roll with Disadvantage when a hostile is within 5 ft (melee spells don't); a mob's ranged declaration gets the same | Rolling or declaring the attack | Change the roll mode in the dialog | [Combat](Combat#reach-and-cover) |
| A damage effect skill ticks itself when its health condition is met | Opening the attack's roll dialog | Untick it | [Damage Formulas](Damage-Formulas#damage-effect-skills) |
| A successful Tactics check gives the party its Attack, Damage or Evade bonus until the combat ends | Rolling Tactics | Remove the effect | [Combat](Combat#tactics) |
| Rank upgrades switch on effects with a Required Rank | Reaching the Rank | — | [Effects and Rules](Effects-and-Rules#where-effects-come-from) |
| Scrolls cast their spell for no Mana and are used up; tomes teach their spell and are used up; ammunition and explosives are spent | Using them | — | [Player Guide](Player-Guide#hotlist-and-actions) |
| Infinite ammunition is never spent | Firing it | Untick **Infinite** | [Character Sheet](Character-Sheet#ammunition) |
| A bomb asks about a handling check before each throw | Throwing it | Answer **No** | [Character Sheet](Character-Sheet#bombs-and-explosives) |
| A hotlisted weapon swaps into your hand | Attacking with it | Cancelling the roll swaps it back | [Player Guide](Player-Guide#hotlist-and-actions) |
| Using the last of a consumable removes it | Using it | — | [Player Guide](Player-Guide#chat-cards) |
| Blank scrolls and tomes ask for their spell and Rank; "Tome of ..." finds its spell by name | Adding, importing, or opening one from a loot box | — | [Player Guide](Player-Guide#hotlist-and-actions) |
| Torch places a light orb; Puddle Jumper teleports the caster and willing allies to free spaces | Casting | **Place light orb** / **Resolve teleport** on the card | [Character Sheet](Character-Sheet#spells-with-their-own-tools) |

## Effects and conditions

| What happens by itself | When | Turn off, or do by hand | More |
| --- | --- | --- | --- |
| Triggered rules fire: Apply Condition, Reduce Condition, Note, rewards, short buffs | On their trigger: a roll result, being hit, a kill, healing, using an item… | Switch the effect off | [Effects and Rules](Effects-and-Rules#triggers) |
| Standard debuffs carry their own rules (Disadvantage, Advantage against, Modifier Loss) | The debuff lands | — | [Effects and Rules](Effects-and-Rules#rules-built-into-the-standard-debuffs) |
| Immune creatures shrug off a debuff, and the System AI says so | The debuff is applied | — | [GM Guide](GM-Guide#conditions) |
| Durations end on the clock, or on events (a rest, a safe room, being healed, leaving the floor…) | The event | Remove it by hand | [Effects and Rules](Effects-and-Rules#durations) |
| Item effects apply only while held or equipped, and never while broken | Equipping, breaking, repairing | — | [Effects and Rules](Effects-and-Rules#where-effects-come-from) |
| Gear set bonuses go on and off with the number of pieces equipped | Equipping | **Gear sets (homebrew)** | [Gear Sets](Gear-Sets) |
| A race's or class's benefits become abilities with their rules, and ask for their choices | Applying the race or class | — | [Effects and Rules](Effects-and-Rules#benefits-with-rules-and-choices) |

## Time, upkeep and advancement

| What happens by itself | When | Turn off, or do by hand | More |
| --- | --- | --- | --- |
| With Mana Recovery, Combat Recovery restores mana at Clean Up, and calm hours on the clock ask the GM about Hourly Recovery | Clean Up; each calm hour | **House rule: Mana Recovery**; **Calm hours recover on the clock** | [House Rules](House-Rules#mana-recovery) |
| The clock runs in real time; pause and combat stop it | **Start** in Time & Timers | **Pause** | [GM Guide](GM-Guide#time-and-timers) |
| Countdowns and the floor collapse count down | The clock moves | Edit or pause them | [GM Guide](GM-Guide#time-and-timers) |
| Once-a-day uses reset (grinding, training rooms, meals, showers, the crafting boost) | Each new game day | — | [GM Guide](GM-Guide#time-and-timers) |
| Rests restore health and mana, clear the debuffs that rests clear, and move the clock; one card for the party | A rest in Party Upkeep | **Automate upkeep** off: you are asked each time | [GM Guide](GM-Guide#party-upkeep) |
| Advancement rolls (mid-floor, end of floor; safe room from Time & Timers), Level Up and stat points | Party Upkeep | **Automate upkeep** | [GM Guide](GM-Guide#party-upkeep) |
| Personal Space upgrades shorten rests, add slots, boost grinding and crafting | A member is **here now** | **Personal Spaces (homebrew by TallJustin)** | [Personal Spaces](Personal-Spaces) |
| Player upkeep requests go to the GM to approve | A player asks | **Allow player upkeep without time skips** | [GM Guide](GM-Guide#party-upkeep) |
| The crawlers-remaining message for a new floor | The party first reaches a floor with a count | The announcement switch in Leaderboard & Population | [GM Guide](GM-Guide#leaderboard-and-population) |

## Loot, items and crafting

| What happens by itself | When | Turn off, or do by hand | More |
| --- | --- | --- | --- |
| Auto-loot rolls a chance per party crawler for a sealed box | Its timer, every so many minutes of play | Stop the timer | [GM Guide](GM-Guide#loot-boxes) |
| Loot boxes roll their contents from the active loot system (Default, Homebrew or Custom) | Opening a box with nothing prepared (or only its Gold, with **Roll Gold when opened**), Auto-loot | Pick or edit the system in the **Loot Box Manager**; prepare contents by hand | [GM Guide](GM-Guide#loot-box-manager) |
| With Item Economy, loot arrives priced | Opening a box | **House rule: Item Economy** | [House Rules](House-Rules#item-economy) |
| Table upgrade items install on a crafting table | Using one, or dropping it on the crawler | — | [Crafting](Crafting#table-upgrades) |
| Achievement rewards are given with the achievement, and taken back by Undo | Awarding it | Leave **Linked rewards** empty | [GM Guide](GM-Guide#crawler-awards) |
| Every item records its owners, uses and loot box | Changing hands, use, opening a box | — | [Item Value](Item-Value#history) |
| Determine Value 15 toasts a new item's value | Items arrive | **Determine Value perks** covers ranks 1 and 5 only | [Item Value](Item-Value) |
| Crafts go through without the GM | Crafting | **Crafting approval** | [Crafting](Crafting#approval) |
| A crafting table can gain a tier on each new floor, up to tier 10 | The owner reaches a new floor | — | [Crafting](Crafting#what-crafting-uses) |

## Followers

| What happens by itself | When | Turn off, or do by hand | More |
| --- | --- | --- | --- |
| Pets gain levels (two per crawler level to 15) and stat points | The crawler levels up | — | [Pets, Mounts and Minions](Pets-Mounts-and-Minions#levels-and-stat-points) |
| Pet and minion skill Ranks follow the floor | The floor changes | **Rank override** | [Pets, Mounts and Minions](Pets-Mounts-and-Minions#skills-and-spells) |
| A rider and its mount move together | The rider is mounted (**M**) | Press **M** again | [Pets, Mounts and Minions](Pets-Mounts-and-Minions#riding) |
| Minions become Bereft when their crawler dies | The crawler dies | Give a new command | [Pets, Mounts and Minions](Pets-Mounts-and-Minions#bereft-minions) |
| Clockwork copies appear, join the fight, and explode at 0 Health or when the spell ends | Casting, damage, the duration ending | — | [Pets, Mounts and Minions](Pets-Mounts-and-Minions#clockwork-triplicate) |
| Raised minions fall dead again | Their condition ends, or they die | **Release** them | [Pets, Mounts and Minions](Pets-Mounts-and-Minions#minions) |

## Tokens and the canvas

| What happens by itself | When | Turn off, or do by hand | More |
| --- | --- | --- | --- |
| Token size follows the creature's size | New or imported actors, and size changes | Resize a token by hand: it keeps its size | [GM Guide](GM-Guide#mobs-bosses-and-npcs) |
| Crawler tokens see 60 ft | New crawlers, and once for a world's crawlers with no sight range set | Change the prototype token's vision; a set range is kept | [GM Guide](GM-Guide#mobs-bosses-and-npcs) |
| Effect badges round the token, with stack counts | Effects change | — | [Effects and Rules](Effects-and-Rules#conditions-and-stacks) |
| Minimap markers follow what the actor is | Always | **Minimap** in the token controls hides it | [GM Guide](GM-Guide#the-minimap) |
| Crawler frames show health, mana, effects and kills live | Always | Collapse them from their header | [GM Guide](GM-Guide#crawler-frames) |
| A Torch light orb trails its caster | The caster moves out of the orb's reach | Right-click the orb to lock it; **Torch orb follows its caster** | [Character Sheet](Character-Sheet#spells-with-their-own-tools) |
| The Action HUD follows your selected token | Selecting one of your tokens | **Action HUD** setting | [Player Guide](Player-Guide#action-hud) |

## Animations

With the **Automated Animations** module (and the free **JB2A** animations) active, CrawlSpace sets it up for you:

- When the GM loads the world, CrawlSpace adds animation entries to Automated Animations' recognition menus for its weapons, attack skills and spells, using free JB2A animations only. An entry matches any item whose name contains its label, so "Heal" covers Heal Self and Heal Others.
- Entries the world already has, or that you edit later, are never overwritten.
- Animations play from the acting token at your targets, for attacks, skills, spells and consumables. Misses can show as misses.
- Clockwork copies have their own explosion animation when they end.
- Mob attacks play by name too, so a mob's "Bowie Knife" uses the Knife entry. Each attack row on the mob sheet has a biohazard button that opens the Automated Animations menu for that attack alone; its settings are kept on the mob. A declared attack plays once it's resolved: when the GM rolls its damage, or as soon as every crawler has avoided it. It plays at each crawler it ends up targeting (after any Catch or Taunt): a miss on those who evaded, a hit on the rest, Shield Blocks and Blade Claps included.

Turn it off with **Automated Animations defaults** (world setting). Turning it back on adds back any entries you had deleted.

Automated Animations and JB2A are separate modules, installed from Foundry's module list.

## With CrawlSpace Atlas

The [[CrawlSpace Atlas]] module automates the minimap senses and traps. Each has its own switch in Atlas's settings:

| What happens by itself | Setting |
| --- | --- |
| Find Trap shows traps within range, and from Rank 5 stops a crawler's move before one | **Skills: Find Trap**, **Skills: Find Trap stops movement** |
| Pathfinder, Acute Ears, Find Crawler and Hide in Shadows change what the minimap shows | **Skills: Pathfinder**, **Skills: Acute Ears**, **Skills: Find Crawler**, **Skills: Hide in Shadows** |
| Ping reports what answered, and shows the GM who it affected | **Skills: Ping**, **Skills: show the GM who a Ping affected** |
| Zones tell players where they are; traps tell the GM who stepped in | Each zone's and trap's region behavior |

## What stays by hand

- Conditions whose end is described in words, such as *until treated with an antidote*, don't end on a timer. An item or effect with a [Reduce Condition](Effects-and-Rules#reduce-condition) rule removes them when it's used (an Antidote takes Poisoned off). Otherwise the GM removes them.
- Experiments at the crafting bench: the GM judges them.
- Story choices: quests, the leaderboard, titles, and which achievements to award.
