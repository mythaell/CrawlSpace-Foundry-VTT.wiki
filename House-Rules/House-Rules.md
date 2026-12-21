House rules are optional rules from the community. Each is off until the GM turns it on in the **Homebrew** settings window (see [GM Guide](GM-Guide#homebrew-settings)).

## Mana Recovery

**House rule: Mana Recovery** is by **Taldak** (Discord: Taldak1337), first coded by **Rob** (rtwarren on GitHub; Discord: bobbo_w). It changes how crawlers get mana back:

| Part | What it does |
| --- | --- |
| Calm Hours | Each hour of **Hourly Recovery** gives 20% of max mana (at least 5) instead of 5. Health recovery is unchanged. |
| Combat Recovery | At **Clean Up**, a crawler who cast no spell that round and isn't Dying gets back half the floor number in mana, rounded up. Attack spells cast from the Attacks table, the hotlist or the Action HUD count as casting. |
| Meditation | A **Meditate** action in Party Upkeep: an INT check against 10 + Floor, once an hour, not in combat. A Critical gives 20% of max mana, a Success or Amazing Success 10%, a Fail or Major Fail 5%, a Critical Fail nothing, rounded up. Mana already above max (a temporary boost) is never lowered. |
| Rests | Short, Long and Full Rests already work this way, so they are unchanged. |

Meditating doesn't move the clock. Afterwards the GM is asked whether to skip 10 minutes for it; the Meditation counts either way. It takes that hour's mana: the Hourly Recovery for the hour it falls in (or one starting less than an hour after it) gives health but no mana for that hour.

### Calm hours on the clock

**Calm hours recover on the clock** (on by default; it only matters with Mana Recovery on) handles time that passes while the clock runs. Each whole hour the clock passes with party crawlers out of combat, the GM gets a prompt listing them. Tick who rested: they get an Hourly Recovery for those hours, without skipping time. Anyone left unticked loses those hours. The count starts again when combat ends or a rest finishes, and rests and grinding never offer their own hours. Turn it off to run Hourly Recovery only from Party Upkeep or the Time window.

## Item Economy

**House rule: Item Economy** is from the unofficial fan supplement *Dungeon Crawler Carl RPG: Item Economy* by **flamepulse** (Discord: flamepulse). It gives items prices, and lets crawlers buy, sell, haggle and pay for services.

### Turning it on

Tick **House rule: Item Economy** in the Homebrew settings window. When you turn it on, you are asked whether to price the world's items: every item in the world or on an actor with no gold value gets the rule's price. A value someone already set is never changed. Items the rules can't price (they have no rarity) stay at 0.

With the rule on:

- loot from loot boxes arrives priced;
- the GM gets a **Suggest price** button beside an item's value on its sheet, which sets the price and says how it was worked out;
- [Determine Value](Item-Value#determine-value) reads an item's tier from the rule's price bands, and two more rarities appear: **Mundane** and **Celestial**.

![Suggest price on an item sheet](images/House-Rules/suggest-price.png)

1. How the price was worked out: here Silver gear, normal power
2. **Suggest price**, beside the gold value (GM only)
3. The rarity it prices from

### Prices

Prices are in gold for one unit, and round down.

| Item | Price |
| --- | --- |
| Gear (weapons, armor and other equipment with effects) | By tier: Bronze 50, Silver 500, Gold 3,500, Platinum 15,000, Legendary 60,000, then ×0.5 to ×1.5 for how strong it is. |
| Mundane weapons | By their damage die. Crude ones cost half. |
| Healing consumables | 5 gold for each Health Bar slot healed. |
| Other consumables | By what they do: mana restores, cures, reusable and one-shot items each take their own share of their tier's price. |
| Scrolls | 25 × Rank², more for attack or healing spells and rare ones. |
| Tomes | 250 × Rank², the same way. |
| Crafting tables | 1,000 × tier². |
| Ammunition | Per round; special ammunition by its tier. |

**Not for sale:** Celestial and Unique items, loot boxes, and items tagged **cursed**, **bound** or **nfs**. Merchants won't buy them, and they price at 0.

The Game Content module comes with prices for the book's items.

### Merchants

Any NPC can be a merchant: the GM ticks **Merchant** in the NPC sheet's header. From then on it opens on the **Merchant sheet**, with its **Shop** tab first, then its Stat Block, Effects and Notes.

The gear on the Shop tab opens **Merchant settings**:

![Merchant settings](images/House-Rules/merchant-settings.png)

| Setting | Choices |
| --- | --- |
| This NPC is a merchant | On to trade. |
| Bopca | Makes it a safe room's Bopca Protector (see [Bopca Protectors](#bopca-protectors)). |
| Kind | **Specialty shop**: sells its goods at list price and buys them at half. **General store**: sells anything at 3× list and buys anything at a third. |
| Trades in | For a specialty shop: weapons and ammo, armor and clothing, potions, scrolls and tomes, crafting, supplies. |
| Purse floor | The merchant has 500 × Floor² gold a day for buying from crawlers. 0 uses the crawler's floor. |
| Purse per day | A daily purse of your own instead. 0 uses 500 × Floor². |
| Stock never runs out | For a shop that never sells out. |
| Services | Safe room, lessons, repairs, appraisal (see [Services](#services)). |

The merchant's items are its stock: drop items on its sheet to stock it. Unpriced items get the Item Economy price.

The megaphone on the Shop tab posts a card with a button that opens the shop for every player.

### The Shop tab

![A Bopca's Shop tab](images/House-Rules/bopca-shop.png)

- **Shopping as:** the crawler who is buying, and their gold. Beside it is the merchant's purse left today for buying.
- **Negotiate:** today's negotiation for this crawler, until it's used.
- **Buy, Sell and Services** tabs, and **Personal Space** for a Bopca. The search filters the list.
- **Buy:** buying takes the gold and moves the item to the crawler. A limited stock goes down. The GM can change a row's stock and list price in place, and edit or remove it.
- **Sell:** the crawler's items, each with the merchant's offer. Items the merchant won't take say why: not its trade, bound, not for sale, or worthless. Selling stops when the merchant's purse for the day runs out.
- Trades run on the GM's client, so a GM has to be online.

**Carried goods.** When stock is added, the merchant is marked as carrying a random 10–20% of its physical goods (at least one item). Those are on its person and can be looted. The Stat Block tab lists only them, plus anything that isn't for sale. The GM's sack icon on a Buy row marks or unmarks it as carried.

### Bopca Protectors

A **Bopca** keeps a safe room. It sells food and drink, rents rooms (the safe room services), and from the fourth floor sells Personal Spaces, their Levels and upgrades.

- **Bopca** in Merchant settings turns it on and sets up its stock. The dice beside **Name** roll a Bopca name, and the dice beside **Safe room restaurant** roll a restaurant, with its food and vibe, from the **Safe Room Tables** compendium (250 of each).
- Its food and drink follow the restaurant: a sushi place serves sushi. **Add the Bopca's stock** stocks the menu for the restaurant in the settings, and swaps out the old menu if you changed restaurant. Items you stocked by hand stay.
- **Personal Space** tab: every Personal Space, Level and upgrade, straight from the Personal Space Upgrades compendium. Entries above the shopper's floor are hidden, and those they can't buy yet say why. The GM can change an entry's price for this Bopca. Personal Spaces must be on in the Homebrew settings.
- Negotiating with a Bopca only brings its prices down: 10% a success level, up to 25%. A failure leaves them as they are.

### Negotiation

Once a day, a crawler can **Negotiate** with each merchant: a Negotiation check (a CHA check without the skill), opposed by the merchant's INT.

- Each success level moves that crawler's prices 10% their way for the day, up to 30%: cheaper to buy, better offers to sell.
- A Major or Critical Fail moves them 10% or 20% the other way.
- Nothing sells for less than 70% of its list price.

### Services

A merchant can offer any of these:

| Service | Price |
| --- | --- |
| Safe room | A shower 5, a hot meal 10, a bed 25. |
| Lessons | 100 × the new Rank to raise a skill one Rank. One lesson per skill per floor. |
| Repairs | 10% of list price for each damage step: a broken item is one step, and each point of DR a shield has lost is another. |
| Appraisal | 5% of list price. Afterwards the crawler's player can see the item's value. |
