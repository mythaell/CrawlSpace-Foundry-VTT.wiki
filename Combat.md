
CrawlSpace combat uses Foundry's Combat tracker. CrawlSpace has no initiative: sides act by phase. **Next turn** moves to the next phase rather than the next combatant.

## The five phases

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

In the Mob Action Declaration phase the GM clicks **Declare mob attack** in the combat tracker, or an attack's **Attack** button on a mob or boss sheet. The sheet button opens the same dialog with that mob and attack already chosen. Shift-click it with crawlers targeted to declare straight away. Outside combat, or for NPCs, pets, mounts and minions, the **Attack** button rolls the attack instead.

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

**Undo** on the card reverses it.

## Clean Up

When Clean Up starts, the system:

- deals Clean Up damage from debuffs such as burning;
- applies regeneration (health and mana per round);
- ticks durations;
- removes expired effects.

## Areas and auras

Spells and skills with an **Area** place Foundry Regions (circle, cone, rectangle or line) from their chat card:

- Click to place the area.
- The mouse wheel turns it; right-click skips it.

An area can grow with rank: the highest tier the rank reaches is used. An area marked **At end** is placed at the far end of the first one, such as a fireball at the end of its line.

A circle with an **aura** or **dread** rides on the caster's token. It gives its conditions to the tokens inside, and takes them away as they leave. You choose whether it works on allies, enemies or everyone, and whether it includes the caster. The caster carries a marker condition for the aura, timed by the spell's duration; removing either removes both.

Some placed areas work as auras too. Confusing Fog gives each ally inside it, the caster included, the spell's condition while they stay in the fog, so mobs attack them with Disadvantage.

A placed area goes when its spell's duration runs out, or with the combat for "end of combat" durations.

## Time in combat

While a combat is active, the exploration clock stops. Each complete five-phase round advances the world clock 10 seconds.
