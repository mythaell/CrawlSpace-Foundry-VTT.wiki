A crawler's **followers** are its pets, mounts, minions and vehicles. They are all one actor type (**Pets, Mounts & Minions**), with a **Kind**: Pet, Mount, Vehicle, Minion or Raised minion. This page covers pets, mounts and minions. Vehicles are on [GM Guide](GM-Guide#vehicles).

## Linking a follower

- On the crawler's sheet, open the **Pets, Mounts & Minions** tab. Drop a follower actor on it, or use **New pet**, **New mount** or **New minion**.
- Or drop the crawler on the follower's sheet. The follower's sheet then says **Follows** that crawler. **Unlink** breaks the link.

Linked followers appear under their crawler in the combat tracker and on its crawler frame. The link stays when the follower's sheet is edited.

The Game Content module has a **Pets, Mounts & Minions** compendium: roles, special abilities, level 15 benefits, pet gear and mount upgrades, in folders. The follower sheet's buttons open it.

## Pets

![A pet sheet](images/Pets-Mounts-and-Minions/pet-sheet.png)

1. The crawler it follows
2. Attitude, Guide and Tame
3. Kind: pet, mount or minion
4. Level
5. Health slots
6. Stat points to assign, from the floor
7. Skills and spells
8. Role and abilities

### Starting out

A new pet has STR 2, INT 1, CON 2, DEX 2 and CHA 1, Evade +1, Move 20 and a 10 ft Step.

### Levels and stat points

- **Levels.** When its crawler levels up, a pet gains **two levels** each time until level 15, then one. Any level-up counts: Level Up in upkeep, a level from grinding or Personal Space training, or a level award. A crawler that gains two levels at once (a 1d2 from grinding, an award of 2) levels its pet twice. Grinding hours themselves are the crawler's alone; a pet never grinds.
- **Stat points.** It gains **3 stat points per level**. The sheet shows **Assign N stat points** when some are waiting. Like a crawler's, they can be placed from **Floor 3** (the pet's floor is its crawler's); before that they stay banked, and the button is dimmed and disabled, with the reason on hover. Pets can't raise Intelligence.
- **Health.** A pet's Health Bar slots are its size at level 1, plus one each level, up to **10**.

### Skills and spells

Pets, mounts and minions attack and cast with skills and spells, like crawlers. Their **Rank is the floor number**, even at level 1. Grinding, training and potions don't raise it. A **Rank override** on a skill sets it by hand. Drag skills such as Bite or Back Claw in from the compendium, or **Add skill**.

### Role and abilities

The **Role & Abilities** section holds a pet's role, special abilities, level 15 benefit and, for a mount, its upgrades. Pick a role from the **Role** menu, or drop one from the compendium:

| Role | Level 1 abilities |
| --- | --- |
| Tank | Pick one Pet Special Ability. |
| Aggressive | Gains Back Claw and Bite. |
| Utility | Pick two Pet Special Abilities. |

Changing or removing the role asks first, and takes away the abilities it gave. Cancelling a pick keeps the old role.

Every pet, mount and minion also has **Evade** at the top of the list, an Interrupt Action that rolls its Evade (in or out of combat). It's in the Action HUD's Actions too. In combat it counts as the follower's Evade for the round.

### Resting

When a crawler rests, their pets, mounts and minions recover with them: the same health slots back (1 an hour, 5 on a Short Rest, all on a Long or Full Rest) and the same debuffs cleared. Each gets its own line on the rest card. A dead pet stays dead (see [Death and Regeneration](#death-and-regeneration)), and vehicles don't heal this way.

### Attitude and taming

A pet's **Attitude** toward its crawler is **Hostile**, **Calm**, **Friendly** or **Bonded**.

**Tame** moves it up one step. It takes 20 minutes of careful, direct contact and an Int-Opposed Animal Handling check, against 10 + the pet's INT modifier + the floor:

| Result | What happens |
| --- | --- |
| Success or better (Calm→Friendly) | It moves up a step. |
| Amazing Success or better (Hostile→Calm, Friendly→Bonded) | It moves up a step. |
| Fail, or a Success that isn't enough | It stays as it is. Try again in 20 minutes. |
| Major Fail | It won't change its attitude for 1 week. |
| Critical Fail | It turns Hostile and attacks, and won't change its attitude for 1 week. |

### Guiding a pet into a fight

A pet doesn't fight on its own. **Guide** is an Action: the crawler's Int-Opposed Animal Handling check.

| Result | The pet… |
| --- | --- |
| Amazing or Critical Success | is frothing at the mouth: it uses its two Actions as you please for the whole combat. |
| Success | fights alongside you for the whole combat: 2 Actions a round (Evade, Move or Attack), one Attack a round. |
| Fail | stays out of the fight. You may try again with a later Action. |
| Major or Critical Fail | runs out of sight and hides. Find it after the fight and coax it out. |

### Death and Regeneration

Pets die at 0% Health; they don't go through Dying. A pet with a **Regeneration** ability offers to come back. Each time it does, it gains +25% stats, and those boosts stack. Every fifth death it reverts to a level 1 pet instead, and the GM gives it a new weakness, such as a Vulnerability or a skill penalty.

## Mounts

A bought mount starts with Move 30 and a 10 ft Step. Its Health Bar slots are its size; mounts don't level. A mount takes **one** Action a round.

### Riding

1. Select the rider's token.
2. Hover the mount's token.
3. Press **M** (the **Mount or dismount** key, which you can change in Foundry's controls).

Mounting and dismounting each take a Move Action. While mounted, the rider and the mount move together.

- Only mounts can be ridden, or pets with an equipped saddle.
- The mount must be at least one size larger than its rider.
- One rider per mount.

## Minions

Minions come two ways:

- **Minion** actors made for a crawler (**New minion**).
- **Raised minions**: a dead mob raised by a [Raise as Minion](Effects-and-Rules#raise-as-minion) effect. It rises at half its health slots, can be moved and rolled for by the caster's players, and falls dead again when its condition ends, when it dies again, or when it is released.

### Commands

A minion does what it was last told. **Command** asks for the command in words, and posts it to chat ("Skeleton: guard the door"). The sheet shows the current command, or **No command yet**.

### Bereft minions

When a crawler dies, its minions that have no duration become **Bereft**: they carry on with their last command until it is done. Their sheet and card are tagged **Bereft**. Giving a new command clears it.

## Clockwork Triplicate

Clockwork Triplicate is a spell cast on a pet or minion. It uses the [Copies of a pet or minion](Effects-and-Rules#copies-of-a-pet-or-minion) rule:

- The follower splits into three: copies appear beside its token, each with its full set of abilities, named "*Name* (Clockwork 1)" and so on. In a fight, they join the combat beside the original.
- The spell's duration scales per Rank ("1 minute per Rank"; see [Durations](Effects-and-Rules#durations)).
- Each copy needs its own command: an Action and an Unopposed Animal Handling check. From Rank 15, commanding the original commands the copies too.
- A copy that runs out of Health loses Clockwork Triplicate and explodes.
- When the spell ends, all the copies explode and vanish.

It can only be cast on pets and minions, and the follower needs a token on the scene.

## Vehicles

A vehicle is a follower with its kind set to **Vehicle**. Sample vehicles, ramming and explosions are on [GM Guide](GM-Guide#vehicles).

## From a macro

Followers are ordinary actors. A follower's crawler is stored as a UUID on `actor.system.master`.
