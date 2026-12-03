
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

**Auto-advance combat phases** (in the system settings) moves on as soon as everyone on the acting side has clicked **Done for this phase**.

## Mob declarations

In the Mob Action Declaration phase the GM clicks **Declare mob attack** in the combat tracker, or an attack's **Attack** button on a mob or boss sheet. With crawlers targeted, the sheet button declares the attack against them straight away; with none targeted, it opens the same dialog with that mob and attack already chosen. Outside combat, or for NPCs, pets, mounts and minions, the **Attack** button rolls the attack instead.

![Declare, Evade, damage](images/Combat/declare-evade-damage.gif)

*GM on the left, the player on the right. The GM declares an attack on Juno; the player Evades and fails, then ticks Done. The phase moves on by itself; the GM rolls damage and applies it. Juno loses 1 health slot; DR blocks 3.*


1. Pick the mob, its attack and its targets. Bosses, gods and Elites take one action a round for each crawler in the encounter; the dialog shows how many of them each has declared this round (see [GM Guide](GM-Guide#mobs-bosses-and-npcs)).
2. The declaration card shows each target's buttons: **Evade**, **Tank**, **Block** and **Blade Clap** (for crawlers who have it). The card fills in each target's answer as it arrives.

The answers resolve like this:

- **Evade:** the target rolls Evade against the attack.
- **Block:** needs the Shield Block skill and an equipped shield. It can't stop area damage, or magic below Rank 5. A success still hits, but the damage is halved (and from Rank 15, reduced by STR too).
  - A Shield Block that Major Fails costs the shield 1 DR, and a Critical Fail costs 2.
  - A shield with no DR left breaks.
- **Tank:** the target takes the hit. Targets who never answer count as tanking.

In Mob Actions Resolution, **Roll damage** on the declaration rolls damage for every target that was hit. Area attacks hit automatically.

### Mob Advantage and Disadvantage

The GM doesn't roll a d20 for mobs, so Advantage and Disadvantage move the mob's numbers instead:

- **Advantage** adds 5 to the attack's to hit (or the mob's Evade, or whatever is being rolled against).
- **Disadvantage** takes 5 off.

The declaration dialog's **Mob Advantage** picks the mode:

- **From effects** (the default) works it out from the mob's own effects and debuffs, and each target's conditions, such as Held, or standing in Confusing Fog.
- **Normal**, **Advantage** or **Disadvantage** sets it by hand.

Reasons for Advantage and Disadvantage cancel one for one, and whatever is left counts once. The declaration card shows each target's to hit and mode.

Against a Disadvantaged attack, each target's **Evade is free**. A crawler whose free Evade fails can spend an Action on **Evade again**.

A mob that loses a stat modifier (such as DEX from Woozy) loses it from its Evade and its attacks' to hit.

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

Undo goes through the GM's client when a GM is connected, so a player can undo damage on a token they don't own.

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

Spells and skills with an **Area** place Foundry Regions from their chat card:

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

**Special ammunition** can have an area too. It is placed from the attack card when an attack spends that ammunition.

A circle with an **aura** or **dread** rides on the caster's token. It gives its conditions to the tokens inside, and takes them away as they leave. You choose whether it works on allies, enemies or everyone, and whether it includes the caster. The caster carries a marker condition for the aura, timed by the spell's duration; removing either removes both.

Some placed areas work as auras too. Confusing Fog gives each ally inside it, the caster included, the spell's condition while they stay in the fog, so mobs attack them with Disadvantage.

A placed area goes when its spell's duration runs out, or with the combat for "end of combat" durations.

## Time in combat

While a combat is active, the exploration clock stops. Each complete five-phase round advances the world clock 10 seconds.
