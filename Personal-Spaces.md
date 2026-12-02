
**Personal Spaces** are homebrew, by TallJustin (Crawler #7641; Discord: justinthegiant2): a crawler's base, reached from a saferoom. Turn them off with **Personal Spaces (homebrew by TallJustin)** in the system settings (see [Settings](#settings)).

A space is its own actor, of the **Personal Space** type. It holds its upgrades and crafting tables, and lists the crawlers who use it.

## Making a space

1. Create an actor of type **Personal Space**.
2. Drop a crawler on its sheet. The first crawler dropped **owns** the space. Others join as **members** or **guests**.
3. Drop upgrades from the **Personal Space Upgrades** compendium (the sheet has a button to open it), and crafting tables.

Older worlds kept a crawler's personal space as text on the character sheet. Those fields are moved into space actors once, and the old text shows on the new space's sheet.

## The sheet

![A Personal Space sheet](images/Personal-Spaces/space-sheet.png)

1. Level and suggested price
2. What the space does for a crawler inside
3. Owners and members
4. Here now
5. Train
6. Upgrades
7. Use (meals and showers)
8. Installed
9. Who owns the upgrade
10. Crafting tables

- **Level** (1 to 5), with a suggested price and about how many crafting tables a space of that Level holds. More tables than that shows a warning, but is allowed.
- **Members**: owners, members and guests. Each has a **here now** toggle.
- **Upgrades**, each with its owner, its kind (upgrade, attachment, level, table tier upgrade, guild service, coupon or feature) and whether it is installed.
- **Crafting tables**, with their tiers and the attachments on them. They count for [crafting](Crafting) while a member is in the space.
- **What the space does** for a crawler inside, with the upgrades that give it.
- A description.

## Being in the space

A crawler is **in** its space only while its **here now** toggle is on. The toggle is on the space's sheet, and on the GM's rest and grinding panels.

While a crawler is in the space, its installed upgrades can:

- make a **Long Rest** take fewer hours than 8 (0 is instant);
- grant **Good Sleep** for some hours after a Long Rest;
- heal **extra Health Bar slots** on a Short Rest;
- once a day, make one productive **grinding hour** count as several;
- give their own **Active Effects** (the upgrade's Rules tab), such as Advantage on a named check.

These don't stack: the best of each kind counts, and the sheet names the upgrades that give it.

### Training rooms

A training room upgrade puts a **Train** button on each member's row. Training:

- works once per grinding day per room, for a crawler in the space;
- puts the room's hours into the grinding logs of the skills the room allows, up to their Rank;
- rolls the advancement check when a skill's log fills;
- also adds the hours toward the crawler's next level, as grinding hours do, while **Personal Space training counts toward levels** is on (the default).

### Meals and showers

Meal and wash upgrades have a **Use** button, once per dungeon day per crawler:

- **Meals** give a stat bonus you pick, extra Health Bar slots at the next Short Rest, or both. Meals don't stack.
- **Showers** give Advantage on the checks the upgrade names.

### Crafting in the space

Crafting upgrades help crafts made at the space's tables (see [Crafting](Crafting)):

- **Attachments** on a table the recipe needs cut the crafting time, and halve the extra time for batch copies.
- **Tier boosts** raise the space's tables a tier, once a day.
- **Reroll attachments** reroll one failed crafting check per floor.

The craft's chat card lists each upgrade that helped.

Days follow the game clock (see [GM Guide](GM-Guide#time-and-timers)).

**Party Upkeep** uses them. A rest's time skip lasts only as long as the slowest crawler resting needs, and the rest buttons' tooltips say how long each rest takes.

## Leaving a space

Removing a crawler from a space takes the upgrades and tables it owns with it. They are kept on the character, and the box button on its row in another space installs them there. Everything else stays.

## Conjoined spaces

The GM can join two spaces: drop one space actor onto another's sheet. Its members, upgrades and tables move over, keeping their owners, and the dropped space is deleted. Each join has a gold cost, shown before you confirm.

A conjoined space works out its Level from the Levels of the spaces its owners brought. The GM can lock the Level by hand instead, or change the Level an owner brought in the members list.

Party crawlers in a conjoined space see it on the party screen's [Conjoined Space tab](Party-Screen#conjoined-space).

## Roll tables

The **Personal Space Tables** compendium has roll tables for:

- upgrades of tiers 1, 2 and 3;
- crafting tables;
- weird amenities;
- housing rewards from Platinum boxes.

The **Hobby Tables** compendium has two tables of Earth hobbies: **Earth Hobbies (80)**, with a short description for each, and **1000 Hobbies**. They are homebrew compendiums of their own and stay when Personal Spaces are off. When the [Skill Creator](GM-Guide#skill-creator) is on, a drawn hobby's chat card has a **Make skill** button.

## Settings

| Setting | Scope | Default |
| --- | --- | --- |
| Personal Spaces (homebrew by TallJustin) | World | On |
| Personal Space training counts toward levels | World | On |

**Personal Spaces (homebrew by TallJustin)** off:

- the Personal Space compendiums are hidden;
- the Personal Space and upgrade types leave the Create dialogs;
- nothing changes rests, grinding or crafting.

Spaces that already exist are kept. Changing it reloads the world.
