
CrawlSpace combat uses Foundry's Combat tracker. CrawlSpace has no initiative: sides act by phase. **Next turn** moves to the next phase rather than the next combatant.

## The five phases

![The combat tracker](images/Combat/tracker-phases.png)

1. Phase strip: click a phase to jump to it (GM)
2. The acting side, each with a Done box
3. A crawler who is done, dimmed and struck through
4. A follower nested under its crawler

| # | Phase | Who acts |
| --- | --- | --- |
| 1 | Mob Action Declaration | Mobs |
| 2 | Crawler Reaction Phase | Crawlers |
| 3 | Mob Actions Resolution | Mobs |
| 4 | Crawler Action Phase | Crawlers |
| 5 | Clean Up | — |

The tracker shows a strip of the five phases.

- **Highlighting:** combatants on the acting side are highlighted, and finished ones are dimmed.
- **Followers:** pets, mounts and minions are listed under their crawler.
- **Phase cards:** each new phase posts a card to chat.
- **Jumping phases:** the GM can click a phase in the strip to go straight to it.

### Auto-advance

**Auto-advance combat phases** (in the system settings) moves on as soon as everyone on the acting side is done. Combatants can click **Done for this phase**, and most are marked done on their own:

- a mob, once all its Actions are declared (bosses and Elites have one for each crawler);
- a crawler, once it has answered every attack on it;
- a mob in Mob Actions Resolution, once all its damage is rolled. An attack that every target avoided needs no damage roll.

A player's **End Turn** button in the combat tracker marks their crawler done for the phase, even with Actions left. A player with several crawlers in the fight marks the ones they have selected, else their assigned character, else all of theirs not yet done; press it again for the rest.

## Surprise Round

When the crawlers catch the mobs unaware, the GM clicks **Surprise Round** in the combat tracker before the first round. The Surprise Round:

- goes straight to the Crawler Action Phase and then Clean Up, skipping the mob and Reaction phases;
- gives each crawler (and follower) one Action, and the mobs none;
- shows as "Surprise Round" in the tracker. The round after it is round 1.

## Mob declarations

In the Mob Action Declaration phase the GM clicks **Declare selected mobs** in the combat tracker (see below), or an attack's **Attack** button on a mob or boss sheet, the hotbar or the Action HUD. With crawlers targeted, the button declares the attack against them straight away. With none targeted, or with other mobs selected too, it opens **Declare selected mobs** with that mob and attack already picked. Outside combat, or for NPCs, pets, mounts and minions, the **Attack** button rolls the attack instead.

![Declare, Evade, damage](images/Combat/declare-evade-damage.gif)

*GM on the left, the player on the right. The GM declares an attack on Juno; the player Evades and fails, then ticks Done. The phase moves on by itself; the GM rolls damage and applies it. Juno loses 1 health slot; DR blocks 3.*


1. Pick the mobs, their attacks and their targets. Bosses, gods and Elites take one action a round for each crawler in the encounter; the window shows how many each has left this round (see [GM Guide](GM-Guide#mobs-bosses-and-npcs)).
2. The declaration card shows each target's buttons: **Evade**, **Tank**, **Block** and **Blade Clap** (for crawlers who have it). The card fills in each target's answer as it arrives.

The answers resolve like this:

- **Evade:** the target rolls Evade against the attack.
- **Block:** needs the Shield Block skill and an equipped shield. It can't stop area damage, or magic below Rank 5. A success still hits, but the damage is halved (and from Rank 15, reduced by STR too).
  - A Shield Block that Major Fails costs the shield 1 DR, and a Critical Fail costs 2.
  - A shield with no DR left breaks.
- **Tank:** the target takes the hit. Targets who never answer count as tanking.

In Mob Actions Resolution, **Roll damage** at the bottom of the attack card rolls damage for every target that was hit. Area attacks hit automatically.

### Declare selected mobs

**Declare selected mobs** in the combat tracker opens a window that follows the canvas. It also comes as the **Declare Selected Mobs** macro in the **GM Macros** compendium, and as `game.crawlspace.declareSelected()`.

1. **Target** the crawler (or crawlers) being attacked. They show under **Targets**. A targeted crawler, pet, mount or minion that isn't in the combat yet shows as *joins the fight*, and is added to it when you declare.
2. **Select** the mob tokens that attack it. Each gets a row, with an attack picker for each Action it still has this round. Bosses, gods and Elites get one for each crawler, less those already declared or spent moving. Each picker starts on the mob's first attack; pick **No attack** to skip one. Selected tokens that aren't mobs with attacks in the fight are listed and left out.
3. Pick the **Mob Advantage** for these attacks, and click **Declare**. Their attacks go out on one card against the targeted crawlers.
4. The window stays open. Target the next crawler, select the mobs that attack it, and declare again.

The window keeps your attack picks while you change the selection, and a mob that has used all its Actions this round says so.

### One card per crawler

Attacks declared against the same crawlers share one card, so each crawler's incoming attacks stay together:

- A new attack aimed at exactly the same targets as a card this round joins that card, and the card moves to the bottom of the chat. Once every attack on a card is resolved (its damage rolled, or every target avoided it), the next attack starts a new card.
- Each attack on the card keeps its own answers (Evade, Tank, Block, Blade Clap, Catch, Taunt, Intervene) and notes. A tick marks the attacks already resolved.
- **Roll damage** shows at the bottom of the card once every attack on it has been answered (or resolved). It rolls damage for every attack on the card that hit someone. A single attack gets the same card.
- **Answer all.** While a crawler has two or more attacks on the card and something left to answer, a row at the top of the card offers **Evade all**, **Block all** and **Tank all** for that crawler. Each gives that answer to every attack it hasn't answered that allows it: Block all skips attacks a shield can't block.
  - Each attack still gets its own roll. The roll dialog opens for the first roll only; the rest roll straight away.
  - **Free Evades first.** While any attack on the card gives the crawler a free Evade (a Disadvantaged attack, such as a ranged mob with a crawler within 5 ft, or one they Taunted at Taunt Rank 5), the button reads **Roll free Evades** and rolls only those. Afterwards it is **Evade all** again: every attack still unanswered, plus the free Evades that failed, rolled again with the round's one Evade Action.
  - **Blade Clap**, **Catch** and **Taunt** stay on each attack. Blade Clap is used once per Action, so it never covers every attack.
- **Catch and Taunt** take an attack meant for someone else. A player sees them only while they own at least one crawler in the fight that the attack doesn't target, so a player whose only crawler is attacked doesn't see them, but one who also plays the crawler beside it does. The GM always does. See [Taunt and Catch](#taunt-and-catch).
- **Damage on the card.** Once an attack's damage is rolled, its total shows on that attack's own title line. A damage roll kept from the players (a GM-only roll) shows on the GM's card only.
- **Click for the dice.** Click a result (such as *Evade 12 · Near Miss*, or a Taunt's result) or a damage total to show that roll on the card, its dice open as in the chat log. Click it again to hide it.
- **One apply row.** Below the attacks, the card's total damage and four buttons: **½**, apply, **×2** and heal. They act on the selected tokens. Each selected token takes the damage of every attack rolled against it (all of the card's damage, for a token none of them hit), each attack applied on its own with its damage types, so resistances, DR, a failed Evade's extra damage and a successful Shield Block still count per attack. Heal heals the same total.
- **Debuff buttons.** A target who failed to avoid an attack that carries a debuff gets a button for it, such as **Burning** for a Bad Llama's Lava Spit. It gives the debuff to that target (the selected tokens only if the target is gone). Other words for a standard debuff work (Burning gives Burned, Poison gives Poisoned), an entry naming several (Take Down and Terrified) gives each, and a mob's own condition the system has no rules for (Webbed) is added as a plain condition with that name.

### Taunt and Catch

- **Taunt** (Select your own token first, then click **Taunt** on the attack): you roll the Taunt skill (CHA) against the mob's INT Difficulty. Without the skill you roll CHA at Disadvantage.
  - **Reach:** Taunt reaches mobs within 30 ft, or 60 ft from Taunt Rank 10. A mob further away asks before you Taunt anyway.
  - **Success:** the attack moves to your own attack card (your open card this round, or a new one), with your Taunt result on it. The card it came off keeps the attack's line, saying *Taunted onto Jesse's card.*
  - **Amazing or Critical Success:** a window lists this round's other unanswered attacks from mobs within reach; pick one more (Amazing) or two more (Critical) to take as well.
  - **Taunt Rank 5:** a free Evade against each attack you Taunted. If it fails, Evade again spends your Evade Action. From Rank 15 the free Evade has Advantage.
  - **Fail:** the attack stays where it was, and its card says *Jesse attempted to taunt Gnawtria but it failed.* While a die could still make it a Success, an ally can **Intervene** on that line; if the Taunt then succeeds, the attack moves to the taunter's card.
- **Catch:** you take the hit in the ally's place and Tank it, no roll. Your Catcher skill's Ranks add DR against the caught hit (+5 at Ranks 5, 10 and 15), and from Rank 15 the hit's debuffs don't land on you.
- **Trying them untrained:** on the tutorial floors (1 to 3), a crawler who Taunts or Catches without the skill gets it on their sheet at Rank 0, marked, so it can be learned at upkeep like any untrained skill.

### Pop-outs and chat scrolling

- **Pop out attacks on my crawlers** (each user, on): when mobs declare attacks on a crawler, the card opens in its own window for the crawler's owners. It updates as attacks are answered and damage is rolled, and when more attacks join the card the window follows it. Hits and misses keep their colours there.
- **GM: pop out every attack card** (each user, off): the GM gets the same window for every attack card.
- **Attack card rolls only on the card** (World, on): Evade, Shield Block and Blade Clap rolls, Taunt checks, Intervene dice and damage rolls made from an attack card show only on that card, not as their own chat messages. Dice So Nice still shows the dice. A defense roll kept off the chat this way gets a star button on the card to reroll it with AI Favor. Turn the setting off to post each roll as its own card again (the rolls already made then show too). Damage applied from the card still posts its health change card, with **Undo**.
- **Scroll chat to new cards** (each user, on): turn it off to stop the chat log jumping to the bottom for every new card. Your own typed messages still scroll it. For the GM, a card more attacks join is then updated where it is, instead of moving to the bottom of the chat.

### Mob Advantage and Disadvantage

The GM doesn't roll a d20 for mobs, so Advantage and Disadvantage move the mob's numbers instead:

- **Advantage** adds 5 to the attack's to hit (or the mob's Evade, or whatever is being rolled against).
- **Disadvantage** takes 5 off.

The declaration dialog's **Mob Advantage** picks the mode:

- **From effects** (the default) works it out from the mob's own effects and debuffs, and each target's conditions, such as Held, or standing in Confusing Fog.
- **Normal**, **Advantage** or **Disadvantage** sets it by hand.

Reasons for Advantage and Disadvantage cancel one for one, and whatever is left counts once. The declaration card shows each target's to hit and mode.

Against a Disadvantaged attack, each target's **Evade is free**, and the card labels it **Free Evade**. A crawler whose free Evade fails can spend an Action on **Evade again**. A crawler's Evade Action counts once a round: if it was already spent on another attack, Evade again costs nothing more, and the card says so.

### Size

Size classes change attacks. By default, the difference must be 4 classes, as in the Core Rulebook. **Size rule: classes apart** in the Combat settings changes it, and 0 turns the rule off.

- A crawler attacking a target that many classes **larger** rolls with Advantage, and one that many classes **smaller** with Disadvantage.
- A mob's attack moves the target's Difficulty by 5 instead. A crawler facing a mob attack Disadvantaged by size gets the free Evade.
- A Disadvantaged **melee** hit from the bigger attacker adds the attacker's size to the damage.

Size counts with the other Advantage and Disadvantage reasons, and shows in the roll dialog and on the attack, declaration and damage cards.

### Reach and cover

- A **ranged attack**, or a spell cast at range, with a hostile token within 5 ft of the attacker has Disadvantage. The roll dialog says who is in reach.
- **Melee spells don't.** A spell whose Range is Melee, Touch, Self, 5 ft or blank counts as melee, and so does a magic weapon swung in melee.
- **Areas from the caster don't either:** a Cone, Line, Burst or Emanation, a self-targeted area around the caster, or an aura on the caster. An area thrown at a point away, such as a Blast or Fireball, still does.
- A mob's ranged attack works the same way: with a crawler within 5 ft of the mob, its Difficulty drops by 5, the targets get the free Evade, and the declaration card says why. Picking the mode by hand in the declare dialog replaces it.
- **Target in cover** is a toggle in the roll dialog of a ranged attack or ranged spell. It isn't offered when every target is within 5 ft, since cover doesn't count at melee range.

## Actions and movement

The **action economy tracker** counts each combatant's Actions, Interrupts, Steps and Moves every round. It never blocks anything: it shows what has been used so the table can see it.

- **Where it shows:** pips and Step/Move left on each combat tracker row, on crawler frames, and under the Action HUD portrait. The GM and the token's owner can add or take away an Action, undo, or reset movement from the tracker.
- **What counts:**
  - action rows, the hotlist and attacks use an Action, and so does a skill, spell, potion or scroll used from the sheet, the Action HUD or a macro (a Passive skill posting its card doesn't);
  - using the same attack or action again uses another Action;
  - Evade and Shield Block count once a round, and Blade Clap each time it is used;
  - the free Evade against a Disadvantaged attack costs nothing;
  - bosses, gods and Elites have one Action for each crawler in the encounter;
  - mobs and minions get one free Step and Move a round, in any phase. Moving past it spends one of their Actions not yet declared as a Move Action, with its own Step and Move. The mob then has one fewer attack to declare, and the declare dialog counts it.
- **Step first, then Move.** Every Action carries a Step. Moving past the Step uses that Action as a Move.
  - In the Crawler Action Phase, each Action left gives a Step and then a Move.
  - With no Actions left, a crawler still has two Steps.
  - An Interrupt's Step must be taken in the phase it was used, and whatever isn't walked is lost. In the Reaction Phase, only the Step is available, since a Move isn't an Interrupt.
- **The ruler and drag highlight** show the distance moved and colour it: **yellow** for a Step, **green** for a Move, **red** for movement that can't be afforded this round. Red is a warning only.
- **Conditions:** Stiff Legs removes Steps. Held and Terrified remove Steps and Moves. Staggered and Sepsis take the next Action's Step and Move. Paralyzed leaves no Actions, and Shocked takes one away. Take Down's first Step is spent standing up. The **Movement Limit** effect rule lets homebrew effects do the same.
- Movement is Foundry's own movement history, so it resets when a new round starts.

Settings: **Action economy tracker** (World, on), **Step and Move ruler colours** (each user, on) and **Warn when out of Actions** (World, off).

A mob that loses a stat modifier (such as DEX from Woozy) loses it from its Evade and its attacks' to hit.

## Evade results

How well an Evade goes changes more than hit or miss:

- **Major Fail:** the Floor is added to the damage, and the crawler gets a **Minor Injury** after combat.
- **Critical Fail:** the damage is doubled, and the crawler gets a **Major Injury** after combat.
- **Amazing or Critical Success:** the crawler has Advantage on their next Attack against that mob.

**Dodge** adds to Evade through its Ranks. Below Rank 5 every Evade marks it for advancement; from Rank 10 Evades against ranged attacks and spells have Advantage; at Rank 15 Evading uses no Action.

A mob attack's **debuff on a failed Evade** can depend on how bad the fail is: *Stunned, or Paralyzed (Major Fail)* adds Paralyzed only on a Major Fail or worse, and *(Critical Fail)* only on a Critical Fail.

When combat ends, a card lists the injuries from failed Evades, who gets first pick of each kill's loot, and the conditions that ended with the fight. A second Minor or Major Injury becomes a **Long-Term Injury**.

Damage from debuffs (burning, poison and so on) ignores DR but still meets resistances and immunities. When a debuff's damage would drop a crawler to 0%, they get a **Con save** against 10 + Floor; on a success the debuff ends and the damage is avoided.

## Helping each other

| Help | When | How |
| --- | --- | --- |
| **Intervene** | Combat, after a failed roll | Spend an Interrupt to roll 1d6 and add it to an ally's d20 Check. The button shows on the card only when the die could still turn the Fail into a Success, never for a Stat Check or a Natural 1. It also works on a declaration's failed Evade, and on a failed Taunt. |
| **Catch** | Combat, on a mob's declaration | Spend an Interrupt to take the hit in an ally's place. You Tank it; Catcher Ranks add DR. See [Taunt and Catch](#taunt-and-catch). |
| **Taunt** | Combat, on a mob's declaration | Spend an Interrupt and roll Taunt (CHA) against the mob's INT Difficulty. On a success the attack moves to your card, and you can still Evade. See [Taunt and Catch](#taunt-and-catch). |
| **Call a Play** | Combat, before the roll | An action from the Actions compendium: target one ally and roll 2d6 keep highest. It's added to their next Check, and if the Check succeeds without it, it goes to the damage instead. |
| **Help** | Outside combat, before the roll | Target one ally and pick the skill. With Ranks in it you add 1d6, without 1d2. It's added to their next check with that skill. Party Checks don't take Help. |

Select your own token before you click, so the system knows who is helping. A fail by 1 or 2 shows as a **Near Miss**.

## Tactics

Rolling the **Tactics** skill asks which discipline to help: **Attack**, **Damage** or **Evade**. On a success, everyone in the roller's party gets the bonus as an effect.

| Result | Bonus |
| --- | --- |
| Success | +1 |
| Amazing Success | +2 |
| Critical Success | +3 |

- Roll it against a Difficulty. Without one there is no result, so no bonus is given.
- The card names who got the bonus. If the result changes later, from an AI Favor reroll or an Intervene, the bonus changes with it.
- The bonus ends when the combat is deleted from the tracker.
- Using it a second time in the same combat shows a warning but still rolls.
- A GM must be logged in, because the GM's Foundry puts the effect on the party.

Its Rank upgrades:

- **Rank 5:** tick **Observed for 5 minutes** in the roll dialog for Advantage.
- **Rank 10:** once you've used Tactics in a combat, your Call a Play rolls d10s instead of d6s.
- **Rank 15:** the bonus goes to all three disciplines, so it doesn't ask.

## PvP mode

For fights between crawlers, the GM turns on **PvP mode** from the CarlRPG controls. While it's on:

- every crawler in the fight rolls initiative (d20 + DEX) each round, shown on the tracker, and they act in that order, highest first. Equal totals act at the same time;
- with no mobs in the fight, rounds skip the mob and Reaction phases;
- each crawler has one Action a round plus an Evade;
- a crawler attacked by another crawler Evades against the attack's total, from the **Evade** button on the attack card.

## AI Favor

A crawler's **AI Favor** is on the sheet's sidebar.

- **Earning it in combat.** Skills and spells can have an AI Favor rating. When a combat of 3 rounds or more ends, a crawler who used one of them in more than half of its rounds gains that much AI Favor. Only the highest rating earned counts, and a chat card says what was earned. A rating marked "no Damage Effect" doesn't count uses with a Damage Effect ticked.
- **Humans.** A crawler who chose Human as their race (not a human on the first floors) gains 1 AI Favor for each level they gain.
- **Reroll.** Right-click a crawler's d20 roll in chat (an attack, a check or a defense) and choose **Spend AI Favor to reroll**. It costs 1 AI Favor and replaces the roll, and the card notes what it was. A Natural 1 can't be rerolled, and each roll can only be rerolled once. The player who rolled it or the GM can do it.
- **Extra Action.** In combat, a crawler can spend 1 AI Favor for an extra non-Attack Action that round, from the action pips on the combat tracker, once a round.

![Spending AI Favor to reroll](images/Combat/ai-favor-reroll.png)

## Pets, mounts and minions in combat

Followers act under their crawler in the tracker. A pet needs to be **guided** into the fight, a mounted rider and its mount move together, and minions follow their **command**. Clockwork Triplicate splits a pet or minion into copies that each need a command, and explode when the spell ends. See [Pets, Mounts and Minions](Pets-Mounts-and-Minions).

## Boss fights

Starting a combat with a visible boss shows the boss battle splash to everyone, and a health bar for each boss runs across the top of the screen. See [[Boss Battles]].

## Crawler attacks

In the Crawler Action Phase crawlers attack from their sheet:

1. Target tokens first.
2. Click an attack row. The attack card shows hit or miss for each target.
3. Roll damage from the card.
4. Apply it with **Apply ×½ / ×1 / ×2**.

### Applying damage and healing

A damage or healing card has one row of buttons: **½**, apply, **×2** and heal, or just **Heal**. Select the tokens, then click. Targets decide who an attack rolls against, not who takes the damage.

- **Players** can only select tokens they own, so the GM applies damage to mobs. To heal an ally, the ally's player (or the GM) selects the ally's token and clicks **Heal** on the card.
- **Notes above the buttons** list what a target's defense changes, such as a failed Evade's extra damage or a successful Shield Block. They count when that token is selected.
- **The shield button** adds a Shield Block for selected tokens that can block the damage.
- **Heals with a range of Self** (Heal, Heal Self) only heal the caster, whatever is selected. So does the healing from an attack such as Drain Life.
- **Cards about one character** (a potion, Clean Up damage, a fall, a vehicle's explosion) say *Selected, or Jesse*: with nothing selected, they apply to that character.

### What happens when damage is applied

Damage goes through these steps, in this order:

1. Shield effects (shield slots from conditions and spells) absorb whole slots' worth. Non-magic shields let magic through.
2. A successful **Shield Block** halves what is left.
3. **DR** reduces it, unless the attack is **armor piercing**.
4. The damage is split between its damage types. Each part meets the target's immunities, resistances and vulnerabilities.
5. What remains removes whole health slots.

**Undo** on the card reverses the whole action, not only the damage. It puts back exactly what the damage or healing changed, once everything that followed from it has settled:

- the target's health, conditions and effects, and whether it was **Dying** or **Dead**;
- the combat tracker's defeated mark;
- anything the action changed on the attacker, and on the caster who landed the killing blow, such as killing-blow counters and kills.

Undo goes through the GM's client when a GM is connected, so a player can undo damage on a token they don't own. Once undone, the card's damage or healing line is struck through and marked **Undone**, so it no longer reads as applied.

Healing works the other way too: healing a creature above 0 removes **Dead** and **Dying**, and clears its defeated mark.

## Opposed checks

Some skills and spells are checked against a stat of the target rather than a fixed number. Their check type names the stat they oppose: **Int-Opposed**, **Cha-Opposed**, **Str-Opposed** and so on.

1. Target the tokens first.
2. Use the skill or spell. It rolls once.
3. The card compares the roll with each target's own Difficulty: **10 + the target's modifier in that stat + the floor**, and shows success or failure for each target.

Taming and guiding a pet use the same check (see [Pets, Mounts and Minions](Pets-Mounts-and-Minions#attitude-and-taming)).

## Clean Up

When Clean Up starts, the system:

- deals Clean Up damage from debuffs such as burning;
- applies regeneration (health and mana per round);
- ticks durations;
- removes expired effects.

## Areas and auras

Spells, skills, bombs, and weapons and consumables with an **Area** place Foundry Regions from their chat card:

- Click to place the area.
- The mouse wheel turns it; right-click skips it.

**Setting an area.** Tick **Area** in the item's Damage/Healing block. The **Area** block then appears below it. Add an area and pick its shape. Each shape takes one size:

| Shape | Size |
| --- | --- |
| Circle | Radius, in feet. |
| Line | Length, in feet. Lines are 5 ft wide. |
| Cone | Width at its widest point, in feet. Cones are 60°, so they are as long as they are wide. |
| Rectangle | Length and width, in feet. |

An area can grow with rank: add areas under the Rank 5, 10 or 15 tiers, and the highest tier the rank reaches is used. An area marked **At end** is placed at the far end of the first one, such as a fireball at the end of its line. A label (Splash, Blast) names it on the card. **Back to the published area** clears a tier you changed.

Targets with a Half Area Damage effect take half from area attacks.

**Who an area hits.** A token is in an area if the area covers any part of any square it stands in, however little: an area reaching a quarter of a square takes in that square and everything in it. A sliver under half a percent of the square, such as an area just touching its edge, doesn't count. On a gridless scene the token's own footprint is used. Applying area damage goes by the item's latest placed area: a token outside all of it takes no damage, and you're told so.

**Splash.** An area whose label includes *Splash* follows the splash rules: a token reached only by the Splash takes half damage (rounded down), while one also reached by the main area takes full damage. Half Area Damage halves it again. Only the main area is placed by hand; each Splash then lands on the same spot, facing the same way, so a 10 ft Blast and a 15 ft Splash place as one ring.

**Weapons and consumables.** Tick **Area** in their Damage block to give them an area. Their Area block has one area and no Rank tiers, starting as a 10 ft circle.

**Special ammunition** can have an area too. It is placed from the attack card when an attack spends that ammunition.

A circle with an **aura** or **dread** rides on the caster's token. It gives its conditions to the tokens inside, and takes them away as they leave. You choose whether it works on allies, enemies or everyone, and whether it includes the caster. The caster carries a marker condition for the aura, timed by the spell's duration; removing either removes both.

**Effects in an area.** An item's effect set to apply **In area** goes on the placed area, which stays where it was put. Tokens of the kind it affects (Friendly, Hostile, Neutral or Everyone) carry it while they're inside and lose it when they leave; the caster gets no marker. Confusing Fog works this way for friendly tokens, so mobs attack anyone of the party inside it with Disadvantage. See [Where effects come from](Effects-and-Rules#where-effects-come-from).

For example, a **smoke bomb**: a consumable with **Area** ticked and no damage formula, whose effect has the rule [Advantage / Disadvantage](Effects-and-Rules#advantage--disadvantage) with **Attacks against you** and **Disadvantage**, applying **In area** to **Everyone**. Anyone in the smoke is attacked with Disadvantage.

A placed area goes when its item's Duration runs out. With no Duration, it lasts as long as the longest of its in-area effects at the item's Rank (Confusing Fog's 2 rounds at Rank 1). It goes with the combat for "end of combat" durations. Deleting it takes its effects off everyone inside.

## Time in combat

While a combat is active, the exploration clock stops. Each complete five-phase round advances the world clock 10 seconds.
