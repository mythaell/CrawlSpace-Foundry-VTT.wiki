
The **Import** button at the top of the Actors sidebar reads three kinds of file from the CrawlSpace app:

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

## Importing again

Importing the same export again **updates** what the last import made instead of making copies:

- **Kept:** the folder, ownership and sort order of each document.
- **Replaced:** content and embedded items, effects, pages and table results.
- **Scenes:** the notes, tokens and other pieces the import placed are replaced. Anything you added to the scene yourself stays.

A document you deleted is imported fresh.

**Check these crawlers.** When an account export has characters that might already be in the world but the export can't confirm it, the import asks about each one: **import as a new crawler**, or **replace** a crawler it names (with its folder). Replacing resets that crawler to the export, items included.

## Getting the files

In the CrawlSpace app:

- **Characters** export from the character sheet.
- **Party backups** download from the party.
- **Account exports** are sent by the site's admin, or downloaded from the export email's link.
