
## Hotbar macros

Drag any of these onto Foundry's macro hotbar to make a macro:

- an **item**, which uses it;
- an **attack row**, which rolls the attack;
- an **action row**, which uses the action.

Shift-click a macro to skip the roll dialog.

Each user gets a macro of their own, so a player's hotbar never holds the GM's macro. They are script macros: a player whose role lacks Foundry's **Use Script Macros** permission gets a warning instead. The GM can allow it under **Configure Permissions**.

## Edit JSON

For advanced users: **Edit JSON** in the ⋮ menu of any actor or item sheet (skills, spells, gear, every kind) shows that document's data as JSON in a code editor. It's only in that menu, and only for the document's owners.

- **Copy** puts the JSON on the clipboard; **Save as file** downloads it as a `.json` file.
- Paste another actor's or item's JSON into the editor, or **Load file** to read one in, then **Replace** to turn this document into it: name, picture, type, data and effects, and for an actor its items. It keeps its own id, folder and ownership, so links to it still work. Older JSON is updated the way Foundry's own Import Data does it. This can't be undone.
- **Undo changes** puts back the document's current JSON. Ctrl+F opens find and replace.
- Someone who can see the document but not edit it can still copy and save its JSON.

## Update copies

For the GM: **Update copies** in the ⋮ menu of any item sheet (a sidebar item, a compendium item, or one an actor owns) pushes that item to every copy of it in actors' inventories. Use it after fixing an item, so crawlers and mobs who already have it get the fix.

> **⚠️ Warning:** Update copies overwrites every copy with this item's data. Any change made to a copy on purpose is lost: a weapon renamed by its owner, a homebrew tweak to one crawler's spell, an item's own picture, extra damage, notes, effects or rules added to one copy. Check the list in the dialog first, and if a copy was changed intentionally, rename it or make the change again afterwards. It can't be undone.

- **What counts as a copy:** an item of the same kind with the same name, ignoring capitals and spaces at the ends. It looks through every actor in the sidebar and every unlinked token on every scene. Actors in compendiums and other items in the sidebar's Items list are left alone.
- **Confirm first:** a dialog lists how many copies there are and which actors have them. Nothing changes unless you click **Yes**.
- **What each copy takes:** this item's name, picture, data and effects (its rules).
- **What each copy keeps:** its quantity, equipped state and hand, broken state, loaded ammo, Rank and its overrides, advancement mark, cooldown, Soul Collector kill stacks, spell usage (Learned, Inherent and so on), and a loot box's sealed contents.

## `game.crawlspace`

Script macros can call the system through `game.crawlspace`:

| Function | Does |
| --- | --- |
| `useAttack(actorUuid, rowId, {fast})` | Rolls an Attacks row. `fast: true` skips the dialog. Hotbar macros for attack rows call this. |
| `useAction(actorUuid, rowId, {fast})` | Uses an Actions row. |
| `declareAttack()` | Opens **Declare selected mobs** (the same as `declareSelected()`). |
| `declareSelected()` | Opens Declare selected mobs for the current combat (GM): the selected mob tokens' attacks against the targeted crawlers, on one card. The window stays open for the next crawler. `declareAll()` does the same. |
| `reviveSelected()` | Brings the selected dead mob tokens back (GM): 1 health slot and the Dead condition removed. Also the **Revive Selected Mobs** macro in the GM Macros compendium. |
| `openUpkeep(actor?)` | Opens upkeep: Party Upkeep, or one crawler's upkeep. |
| `performUpkeep(uuids, kind, hours = 1, skipTime = false)` | GM only. Runs an upkeep action for the crawlers with these UUIDs. `kind` is one of `short`, `long`, `full`, `hourly`, `safeRoom`, `session` or `floor`. Rests advance the clock unless `skipTime` is true. |
| `rest(actor, kind, hours = 1, {advance})` | One crawler's rest recovery. |
| `openTime()` | Opens Time & Timers. |
| `advanceTime(seconds)` | GM only, outside combat. Advances the world clock. |
| `settleTime()` | Waits for recovery triggered by the last clock change to finish. |
| `openGrinding(actors, hours = 1)` | Opens grinding for these crawlers. |
| `openAwards(actors)` | Opens one Crawler Awards window with these crawlers ticked. |
| `openBuilder()` | Opens the character builder. |
| `importFile(file)` | Imports a CrawlSpace export from a `File`, `Blob` or bytes. |
| `importCharacter(json)` | Imports one CrawlSpace character from its parsed JSON. |
| `importHomebrew(json, fileName?)` | GM. Imports homebrew races, classes, skills and spells with their rules (see [Importing homebrew](Importing-from-CrawlSpace#importing-homebrew)). |
| `fillActorDamage(actor)` | Fills missing skill and spell damage from the compendiums. |
| `calibrateGrid(scene?)` | Starts grid calibration on a scene (the viewed one by default). |
| `startBossBattle()` | GM. Shows the boss battle splash to everyone (see [[Boss Battles]]). |
| `openHeadshotMaker(actor)` | Opens the headshot maker for an actor. |
| `openTokenMaker(actor, {source, foreground, pixelArt})` | Opens the token maker. `source` is the image to start from. `foreground` is the same picture on transparency, used as the creature's own layer for pop-out art. `pixelArt: true` starts it in pixel-art mode (otherwise only GIF images do). |
| `openParties()` | GM. Opens the Parties window. |
| `openNeighborhoodBuilder()` | Opens the neighborhood builder (see [[Atlas Journals]]). |
| `createBlankJournal(tier, folderId?)` | Makes a blank neighborhood, borough, city, province, country or floor page. |
| `compileFieldGuide(boroughPage)` | Compiles a borough's Field Guide journal and item. |
| `openCrafting(actor?)` | Opens the crafting window, for this crawler or the user's own. |
| `openBestiary(actor?)` | Opens the bestiary. Given an actor, its cards can set that actor's portrait or token. |
| `bestiary.registerSource(source)` | For modules: adds a source of creatures to the bestiary, with its own toggle. `bestiary.sources()` lists them. |
| `encounter.open()` | Opens the Encounter Tuner. |
| `encounter.mobCount(partySize, threat)` | Mobs for a fight: `threat` is `weak`, `moderate`, `strong` or `overwhelming`. `encounter.partySize()` is the players' party size, `encounter.enabled()` whether the tool is on. |
| `skillCreator.open({actor})` | Opens the Skill Creator. With an actor, the skill goes onto that crawler, and its owner may use it; without one, GM only. `skillCreator.randomHobby()` picks a hobby. |
| `leaderboard.open()` | Opens Leaderboard & Population. |
| `leaderboard.announcePopulation(floor)` | Posts the crawlers-remaining card for a floor. |
| `stats.get(actor)` | The actor's gameplay stats (see [Stats](Character-Sheet#stats)): `encounters`, `kills.mobs`, `kills.blows`, `damage`, `healing`, `downed`, `deaths`, `potions`, `scrolls`, `lootBoxes`, `gold`, `deepestFloor`, `checks`/`attacks`/`defenses` by result, `answers`, and `uses` (name, type, count). Null for mobs and NPCs. |
| `stats.reset(actor)` | GM. Starts an actor's stats over at 0. |
| `minimapMarker.of(token)` | What a token shows as on the minimap: `{category, shape, color}`. |
| `config` | The system's configuration: damage types, debuffs, phases and so on. |

Example: a long rest for every selected crawler token.

```js
const uuids = canvas.tokens.controlled.map((token) => token.actor?.uuid).filter(Boolean)
await game.crawlspace.performUpkeep(uuids, 'long')
```

The easiest way to get a row macro is to drag the row to the hotbar, then edit the macro it makes.

Actors and items are ordinary Foundry documents. Use Foundry's API for everything else: `actor.update`, `actor.createEmbeddedDocuments`, `fromUuid` and so on. Owned items also have `item.use({fast})`, which is what item hotbar macros call.
