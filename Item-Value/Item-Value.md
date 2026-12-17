Items have a **gold value**, and every physical item keeps a **History**. Players learn about both through the **Determine Value** skill.

## Gold value

Weapons, equipment, consumables, tattoos, loot, crafting materials and crafting tables have a **Gold value**: what one unit is worth. Values are whole numbers and round down.

The GM sets it in the item sheet's left-hand summary column, under the quantity. With the [Item Economy](House-Rules#item-economy) house rule on, a **Suggest price** button beside it prices the item by that rule, and loot arrives priced.

Players don't see it by default. A player sees an item's value only if:

- the world setting **Players see item gold values** is on (it shows every value, read-only); or
- their crawler has **Determine Value** at rank 15 (see below); or
- a merchant appraised the item for them ([Item Economy](House-Rules#services)).

## History

From version 0.9.8.40, every physical item records its own History as it happens:

- **Owners.** Each actor that gets the item is added: when it is dropped on a sheet, traded, crafted, looted or given. An item that moves back to an earlier owner adds them again.
- **Uses.** Each attack with a weapon or explosive, and each consumable used. Uses in a row by the same crawler count up on one line ("Used by Carl ×3").
- **Loot box.** An item that comes out of a loot box records which box it was, its tier and its type.

The History travels with the item, so a former owner's uses stay on it. It keeps the last 40 entries.

The GM sees an item's **History** tab at any time. Players see it at Determine Value rank 5.

On a generated item, the GM also sees the loot generator's rolls at the bottom of the History tab. Players never see them.

Items from before 0.9.8.40 start their History the next time they change hands.

## Determine Value

Determine Value grants more as its rank rises. A crawler's **effective rank** counts, bonuses included. On an item a crawler owns, that crawler's rank counts. On an unowned item (a world item or a compendium entry), the player's assigned character counts.

| Rank | What it shows | Where |
| --- | --- | --- |
| 1 | Sort the inventory by gold value, most valuable first, without showing the values. | **By value** button at the top of the Inventory tab. Click it again for your own order. |
| 5 | An item's former owners and how it has been used. | **History** tab on the item sheet. |
| 10 | Which loot box the item came from ("Came from a Silver Weapon box"). An item that didn't come from a box shows the kind it **would** have come from ("Would have come from a Bronze Apparel box"). | Item sheet, left-hand column. |
| 15 | A new item's gold value. When items arrive in your inventory, a toast lists each with its value, and the item sheets show it. | Notification, and the item sheet. |

Ranks 1 and 5 are homebrew. Turn them off with **Determine Value perks at ranks 1 and 5 (homebrew)**. Items keep recording History with that setting off, so nothing is lost if you turn it back on. Ranks 10 and 15 follow the book and work either way.

The GM always sees everything: values, the sort button, History and loot box origins.

### "Would have come from"

For an item with no recorded box, the guess combines two things:

- **Tier,** from the item's gold value, compared with the most gold each tier's box can hold:

  | Value up to | Tier |
  | --- | --- |
  | 10 | Bronze |
  | 1,000 | Silver |
  | 6,000 | Gold |
  | 12,000 | Platinum |
  | More | Legendary |

  With the Item Economy house rule on, the tiers follow its price bands instead (up to 75 Bronze, 750 Silver, 5,250 Gold, 22,500 Platinum, 90,000 Legendary), and an item's rarity, when it has one, wins over its value.

  An item with no value uses its rarity instead (common Bronze, uncommon Silver, rare Gold, epic Platinum, legendary Legendary, unique Celestial).
- **Type,** from words in its name and tags (a sword is a Weapon box, boots Apparel, a potion Survivor's, dynamite Goblin, a wrench Mechanic's), or else from its item type (weapons Weapon, equipment Apparel, consumables Survivor's, materials Crafter's, loot Looter).

It is only a guess, and the sheet says "would have". A recorded box always wins.

### The rank 15 toast

The toast goes to the players who own the crawler, not the GM. Items that arrive together share one toast, for example: "Carl's new loot: Golden Goblet (1,200 gold), Arrows ×20 (1 gold each)". A blank item a player makes on their own sheet (value 0) shows no toast.

## Settings

| Setting | Default | What it does |
| --- | --- | --- |
| Players see item gold values | Off | On: players see every item's value on its sheet. |
| Determine Value perks at ranks 1 and 5 (homebrew) | On | Off: no inventory sort or History tab for players. |

Both are in the **Homebrew** box of the system settings. See [GM Guide](GM-Guide#settings).
