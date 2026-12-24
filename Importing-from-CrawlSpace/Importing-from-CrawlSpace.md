
The **Import** button at the top of the Actors sidebar reads three kinds of file from the CrawlSpace app. To bring in your own homebrew races, classes, skills and spells as JSON instead, see [Importing homebrew](#importing-homebrew).

| File | What it brings in | Who can import it |
| --- | --- | --- |
| Character export (`.json`) | One crawler | Anyone who can create actors |
| Party backup (`.zip`) | The party's crawlers, mobs, items, journals, scenes and map notes | GM |
| Account export (`.json` or `.zip`) | Characters, homebrew and adaptations, macros, and parties | GM |

For a party backup or an account export, a dialog lists what is in the file. Tick what to bring into this world, then click **Import**.

## Images

The `.zip` exports include images: maps, tiles, portraits and tokens. They are uploaded into the world during the import. A `.json` account export has no images, so maps and portraits come in blank. Use the `.zip` from the export email's download link to bring them in.

## Where things go

| What | Where it goes |
| --- | --- |
| Actors, items, journals and scenes | A folder named **CrawlSpace: _name_** |
| Homebrew | A **Homebrew** folder |
| Buffs | A world compendium named **CrawlSpace buffs: _name_** |

Imported party crawlers are added to the party (see [GM Guide](GM-Guide#parties)).

## How entries are matched

A character's skills, spells, items, abilities, achievements, loot boxes, background, race and class are looked up in the compendiums first. The importer checks homebrew, then the system's packs, then other compendiums, then the world. The crawler's own values from the file go on top, including:

- Rank;
- quantity;
- equipped;
- tags;
- notes that differ from the entry's text.

Only what matches nothing is built from the file. Names match loosely, ignoring case, punctuation, plurals and a trailing "(...)", and loose matches are listed in the summary.

- **Backgrounds**: a skill note that names a background ("Background: X", "Hobby - X", or just its name) adds that background and marks those skills as its own.
- **Race and class** bonuses come from the race and class items, so they are no longer counted twice. A human below floor 3 keeps "Human" as plain text, since crawlers pick a race on floor 3.
- **Starting kit**: a crawler missing Unarmed Combat or Heal gets them, Unarmed Combat at Rank 3.
- The app's empty rows (blank abilities, nameless items and buffs) are skipped.

## Importing again

Importing the same export again **updates** what the last import made instead of making copies:

- **Kept:** the folder, ownership and sort order of each document.
- **Replaced:** content and embedded items, effects, pages and table results.
- **Scenes:** the notes, tokens and other pieces the import placed are replaced. Anything you added to the scene yourself stays.

A document you deleted is imported fresh.

**Check these crawlers.** When an account export has characters that might already be in the world but the export can't confirm it, the import asks about each one: **import as a new crawler**, or **replace** a crawler it names (with its folder). Replacing resets that crawler to the export, items included.

## Importing homebrew

**Import homebrew**, at the bottom of the **Items** sidebar (GM only), brings in races, classes, skills and spells written as JSON, **with their rules**. Bonuses then apply on their own, "of your choice" benefits ask the crawler when the race or class is applied, and triggered benefits ("after you kill an enemy…") happen when their trigger does.

1. Write the file. One file can hold a single entry or a batch:

   ```json
   {
     "crawlspaceImport": 1,
     "source": "My Homebrew Document",
     "entries": [
       { "type": "class", "name": "Arena Showboat", "stats": { "str": 2, "cha": 2 },
         "skills": [ { "name": "Performance", "ranks": 2 } ] }
     ]
   }
   ```

2. Click **Import homebrew** and pick the file.
3. The window lists what the file holds and anything wrong with it, entry by entry. Rules are written in a short form and checked by name, so a misspelled rule is caught here.
4. Import into a world folder (named after `source`) or the homebrew compendiums.

An entry with the same name and type already there is replaced, so you can fix a file and import it again.

The full format, with every field, rule and choice, is [`docs/import-format.md`](https://github.com/mythaell/CrawlSpace-Foundry-VTT/blob/main/docs/import-format.md) in the system's repository, with [examples](https://github.com/mythaell/CrawlSpace-Foundry-VTT/tree/main/docs/import-examples). From a macro: `game.crawlspace.importHomebrew(json)`.

## Getting the files

In the CrawlSpace app:

- **Characters** export from the character sheet.
- **Party backups** download from the party.
- **Account exports** are sent by the site's admin, or downloaded from the export email's link.
