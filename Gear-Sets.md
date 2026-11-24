**Gear sets** are homebrew: matching pieces of gear that give bonuses when worn together, such as +1 DR for two pieces of an Iron set and more for the full set. Turn them off with **Gear sets (homebrew)** in the system settings.

## Making a set

1. Create an item of type **Gear Set** in the Items sidebar. Sets work only as **world items**, not inside a compendium or on an actor.
2. On its **Details** tab, drop the set's **pieces** into the **Pieces** box. Weapons, equipment, tattoos and other physical items can be pieces. The **×** removes one.
3. On its **Rules** tab, add an effect for each bonus. Each effect has a **Pieces** number: how many of the set's pieces must be equipped for it. It starts at 2.
4. Give each effect its changes, as for any item effect (see [[Effects and Rules]]).

A set can have several bonuses at different counts, for example:

| Pieces | Effect |
| --- | --- |
| 2 | Iron Set (2): +1 DR |
| 3 | Iron Set (3): +1 STR |

With three pieces on, both apply. Bonuses at the same count all apply together.

## How pieces count

- Pieces match **by name**, ignoring capitals and spaces at the ends. Every copy counts: the compendium entry, a world item and a crawler's own copy. Renaming a crawler's item takes it out of the set.
- A piece counts only while it is **equipped** and not **broken**.
- Each piece counts once. Two copies of the same ring are still one piece.
- An item can belong to more than one set.

## On the crawler

When a crawler has enough pieces equipped, the bonus is copied onto the crawler as an effect and shows on its Effects tab. Taking a piece off, breaking it or dropping it removes the bonuses that no longer have enough pieces.

Changing the set updates every actor at once: its pieces, its bonuses, a bonus's Pieces number, or turning a bonus off. The GM must be logged in for that.

Bonuses work for any actor that equips gear: crawlers, mobs and NPCs.

## On a piece's sheet

A piece's sheet shows each set it belongs to, in the left-hand column:

- the set's name (click it to open the set);
- on an owned item, how many pieces the owner has on ("2/3 equipped");
- each bonus with its piece count. The bonuses the owner has earned are highlighted.

Players see this too, so they know what to look for.

## Turning it off

**Gear sets (homebrew)** is on by default. Off:

- the Gear Set type leaves the Create Item dialog;
- no set bonuses apply. Bonuses already on actors are removed when the world reloads (with the GM logged in);
- existing set items are kept.

Changing it reloads the world.
