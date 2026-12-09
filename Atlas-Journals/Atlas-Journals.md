The system has journal page types for the places crawlers explore, from neighborhoods up to whole floors. They work on their own. The [[CrawlSpace Atlas]] module adds generated maps for them.

## The tiers

| Tier | Holds |
| --- | --- |
| Neighborhood | Quarters, a boss, and the neighborhood's content |
| Borough | Neighborhoods, a borough boss, and a Field Guide |
| City | Boroughs |
| Province | Cities (or boroughs) |
| Country | Provinces (or anything smaller) |
| Floor | Countries (or anything smaller) |

## Making one

The **Atlas Journals** button at the top of the Journal tab opens a menu:

- **New Neighborhood**: the neighborhood builder, step by step.
- **Blank Neighborhood**: an empty neighborhood page to fill in.
- **New Borough**, **New City**, **New Province**, **New Country**, **New Floor**.

### The neighborhood builder

1. **Name & summary.**
2. **Quarters.** Add the neighborhood's quarters. Fill in as much of each as you like; you can come back later.
3. **Boss.** Choose the neighborhood boss and the quarter it is in. This can wait too.

**Create Neighborhood** makes the journal.

## Reading and editing

In a journal, a page reads like an adventure write-up. Linked mobs, NPCs, traps and items are content links: click to open them, or drag them onto the canvas.

Editing a page opens tabs of fields. **Linked lists** take documents in three ways:

- drop a document on the list;
- **Browse**: mob, boss, NPC, trap, item, reward and achievement lists open the [Compendium Browser](GM-Guide#compendium-browser) on the matching tab, where each row's **Add** button puts it on the list. Other lists browse the world and the compendiums;
- or add a **Custom** entry with only a name.

Each list only takes the right kind of document. For example, the Mobs list takes mobs, and the Neighborhoods list takes neighborhood journals.

### Neighborhood pages

| Tab | Holds |
| --- | --- |
| Summary & Overview | Summary, overview and tags |
| Hooks & Stories | Strong starts and story arcs |
| Mobs | Linked mobs |
| Environment | Terrain, atmosphere and hazards |
| Traps | Notes and linked traps |
| Items | Items and quest items, with quantities |
| Achievements & Rewards | Linked achievements and rewards |
| Grinding | Grinding events and complications (with roll ranges) |
| NPCs | Notes and linked NPCs |
| Map | An image map (see [Image maps](#image-maps)) |
| Quarters | The quarters, and the neighborhood map |
| Boss | The neighborhood boss, the quarter it is in, and boss notes |

### Quarters

**Add Quarter** opens a quarter in its own window. A quarter has its own:

- name, description and environment;
- quests, hooks, NPCs and traps;
- mobs, each with a **weight**;
- items, achievements, rewards and grinding encounters;
- **Generic battlemap**: a scene for unplanned fights in this quarter.

The Quarters tab lists each quarter with its counts of mobs, NPCs and traps.

### Mob tables

A quarter's mobs become a Foundry **Roll Table**, named *Neighborhood: Quarter Mobs*:

- each mob is one result, and its weight is its chance;
- bosses are left out;
- the table is made when the first mob goes in, follows the list as it changes, and goes when the list is empty or the quarter is removed.

Deleting a neighborhood journal deletes its mob tables.

### Borough pages

A borough page has these tabs:

- **About:** a description.
- **Map:** an image map.
- **Boss:** the borough boss.
- **Neighborhoods:** drag neighborhood journals onto the list, or browse for them.
- **Field Guide:** see [The Borough Field Guide](#the-borough-field-guide).

### City, province, country and floor pages

Each has a description and the regions it holds. Drag journals onto the list from the Journal tab, or browse for them.

## The Borough Field Guide

On a borough page, **Compile Borough Field Guide** builds a journal for the crawlers:

- a page for the borough and its boss;
- a page for each neighborhood and each of its quarters.

It also makes the item *Borough Field Guide; [Borough]*. Compiling again updates both.

The Field Guide journal is hidden from players. **A player can read it while any actor they own holds the item.** They lose access when no actor of theirs holds one. Access the GM gave by hand is left alone.

With CrawlSpace Atlas, the Field Guide also opens the Borough Map and adds minimap hovers (see [[CrawlSpace Atlas]]).

## Image maps

Every tier's page has a **Map** tab, so you can use a plain image as the map without CrawlSpace Atlas:

1. Pick the **Map image**.
2. Click **Make map scene**. This makes a scene the size of the image, with a 100 px square grid and the image as its background, and links it to the page.

With a scene already linked, the button is **Update map scene** and changes that scene's background. Anyone reading the page can open the image. The GM can also open the scene.

## With CrawlSpace Atlas

- A neighborhood page with no map offers **Generate neighborhood map** (New Neighborhood, named after the page) and **Adopt a scene** (pick a square-grid scene and adopt it). Either links the new map to the page, then asks which zone each quarter is. Once the page has a map, **Edit map** opens the Atlas editor.
- **Neighborhood map** (Quarters tab) links the neighborhood to its atlas scene. Linking it asks which zone each quarter is.
- **Make the Neighborhood Map item** makes the map item players can carry. Set the neighborhood map first.
- Borough and higher pages get **Borough Map** buttons (City Map and so on) for the GM's layouts.

See [[CrawlSpace Atlas]].

## From a macro

| Function | Does |
| --- | --- |
| `game.crawlspace.openNeighborhoodBuilder()` | Opens the neighborhood builder. |
| `game.crawlspace.createBlankJournal(tier, folderId?)` | Makes a blank page: `'neighborhood'`, `'borough'`, `'city'`, `'province'`, `'country'` or `'floor'`. |
| `game.crawlspace.compileFieldGuide(boroughPage)` | Compiles a borough's Field Guide. |
