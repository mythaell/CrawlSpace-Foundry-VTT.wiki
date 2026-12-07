
Crafting runs from the **crafting window**. Recipes are kept on the items they make, crawlers learn them, and anything without a recipe can be tried as an **experiment** that the GM judges.

## Opening it

![The crafting window](images/Crafting/crafting-window.png)

1. Recipes and Experiment tabs
2. Categories, with how many recipes each has
3. Your crafting tables and their tiers
4. Filters: All, Known, Locked, and Can craft now
5. Ready or missing, per recipe
6. What the recipe needs, against what the crawler has
7. Whether crafts go through the GM
8. Craft

- **Crafting** in the [CarlRPG toolbar group](GM-Guide#the-carlrpg-toolbar-group);
- the crafting button at the top of the **Items** sidebar.

It opens for your selected token's crawler, or your assigned character. The GM picks which crawler.

## What crafting uses

- **Crafting materials**: a new item type for ingredients. A material can be marked as a liquid, and can carry **tags** (comma separated) so a recipe can ask for "anything tagged Herb" instead of one item.
- **Crafting tables**: a new item type with a category (Alchemy, Arcanist, Armorer, Engineering, Metalworking, Sapper's, Writing, Tattoo, Mundane, plus any the GM adds), a **tier**, and add-ons such as attachments. A table can gain a tier each time its owner reaches a new floor, up to tier 10. A broken table doesn't count.
- **Skills, spells and tools** the recipe names.

A crawler can use:

- the tables it carries;
- the tables of the [Personal Space](Personal-Spaces) it is in right now;
- a table **found in the dungeon**: a token on the scene whose actor carries a crafting table, within 10 ft of the crawler's token. You pick which table you are working at. Found tables never unlock recipes.

The homebrew items include **Misc. Junk** and tier-1 crafting tables.

### Table upgrades

A **table upgrade** is a consumable whose Details name an upgrade (such as "Ventilation") and the kind of table it fits, or any table. Using it, or dropping it on a crawler, installs the upgrade on one of the crawler's crafting tables: you're asked which table when more than one fits. A table never gets the same upgrade twice. A chat line says what was installed, and one item is used up. Recipes can require upgrades, and the crafting window lists each table's upgrades.

In a [Personal Space](Personal-Spaces#crafting-in-the-space), upgrades can speed crafts up, raise the space's tables a tier for the day, and reroll a failed check once per floor.

## Recipes

A recipe lives on the **Crafting** tab of the item it makes. Any physical item has the tab; only the GM sees it. A recipe has:

- a **category**, and the **method**: standard, mundane (by size), or a quick mix or infusion;
- **ingredients**: items or materials (drag them in), or a tag. An ingredient can be marked *not used up*;
- **requirements**: skills, spells, tables (with a minimum tier and any add-ons) and tools;
- the item's **bonus level** and **bonus kind**, which set the difficulty and time;
- **batches**: extra copies for a little more time, with all the ingredients on hand;
- **Advantage** on the check (for infusions);
- **who can see it**:
  - *Known to all*;
  - *Locked, shown*: players see it with a hint you write, until it unlocks;
  - *Secret*: players don't see it until it unlocks;
- **unlock conditions**: learned (from a book or the GM), owning an item, a skill at a rank, a level, a floor, or a table of a tier;
- an **approval** choice that overrides the world setting for this recipe.

A crawler's copy of an item shows the recipes kept on the item it came from (the item it was crafted from first, then its source), and editing them there changes that item.

### Recipe books

An item can **teach** recipes: drop items onto the **Teaches** list on its Crafting tab, or tick *Teach this item's own recipes*. A crawler who owns the item clicks **Study** in the crafting window to learn them.

## Crafting something

The window lists recipes by category. Filter by **All**, **Known** or **Locked**, or tick **Can craft now**. Pick a recipe to see what it needs against what the crawler has, its difficulty and how long it takes.

**Craft** rolls the best of the skills or spells the recipe needs, plus the lowest tier among the tables it needs. The chat card gives the time it took.

- **Success:** the materials are used up and the item is made.
- **Failure:** the materials are used up, and some come back by how much the check missed: all of them on a near miss, half on a wider one, none on a big miss. Liquids and quick mixes never come back.
- **Critical Fail:** the item breaks. The GM may allow a Repair or salvage.

### Approval

**Crafting approval** (world setting) decides whether a craft needs the GM:

- **The GM approves every craft** (the default): the GM gets a card to approve or decline.
- **Crafts happen automatically.**
- **Automatic for some items**: crafts of the item types, rarities and tags listed under **Auto-approved crafts** go through on their own; the rest wait for the GM.

A recipe's own approval choice wins over the setting.

## Experiments

A player can try something with no recipe: drag materials and items from the crawler's inventory, and the skills or spells being used, onto the **bench**, and drop or describe the item they hope to make. The experiment goes to the GM, and those materials are set aside until the GM answers. The player can take it back before then.

The bench says when the crawler already knows a recipe for exactly this, and warns when the same mix failed before.

The GM gets a card and a review window. The GM can roll a check first, then:

- **grant** it as hoped;
- **edit** it first (an editable copy), then grant it;
- **give something else**: drop the item they get instead;
- **fail** it, with all, half or none of the materials back.

Granting can **save the mix as a recipe** on the item given (on an editable world copy if it came from a compendium), and the crawler learns it.

## Settings

| Setting | Scope | Default |
| --- | --- | --- |
| Crafting approval | World | The GM approves every craft |
| Auto-approved crafts | World | Nothing listed |
| Extra crafting categories | World | None |
