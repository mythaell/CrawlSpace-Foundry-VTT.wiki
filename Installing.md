
## Requirements

You need Foundry Virtual Tabletop **V14**.

## Install from the manifest URL

1. In Foundry's setup screen, open **Game Systems**.
2. Choose **Install System**.
3. Paste this into **Manifest URL** at the bottom, then click **Install**:

   ```
   https://github.com/mythaell/CrawlSpace-Foundry-VTT/releases/latest/download/system.json
   ```

4. Create a world and choose **CrawlSpace** as its game system.

Foundry checks the same URL for updates. When a new version comes out, **Update** appears next to the system in **Game Systems**.

## Hosted Foundry (Forge, Molten, and others)

Hosts that let you install a system from a manifest URL work the same way: paste the URL above into their system installer. A host that only lists systems from foundryvtt.com can't install it until the system is listed there.

## What comes with it

The system installs these compendiums:

| Folder | Compendium | Contents |
| --- | --- | --- |
| CrawlSpace Homebrew | Homebrew Skills | Homebrew skills |
| CrawlSpace Homebrew | Homebrew Spells | Homebrew spells |
| CrawlSpace Homebrew | Homebrew Items | Homebrew items |
| CrawlSpace Rules | Actions | Common actions to drag onto a crawler's Actions table |
| CrawlSpace Rules | Interrupt Actions | Common interrupt actions |

To leave the three homebrew compendiums out of a world, turn off **Homebrew compendiums** in the system settings. The world reloads.

The published game content (book skills, spells, items, races, classes and so on) is **not** included. It belongs to the books' publisher. Bring in your own content, or import it from the CrawlSpace app (see [[Importing from CrawlSpace]]).

## Optional modules

These modules aren't on Foundry's package list. Ask the system's author for a manifest URL, then use **Install Module → Manifest URL**.

| Module | Adds |
| --- | --- |
| **CrawlSpace Atlas** | Generated neighborhood maps, the Atlas editor, zones and traps, a minimap for players, and borough-to-floor maps. See [[CrawlSpace Atlas]]. |
| **CrawlSpace: Game Content** | Compendiums of the game's content: skills, spells, items, mobs, NPCs and lore. It holds the books' text, so it is private. |
| **CrawlSpace: Bestiary** | A bestiary window of creature portraits, with buttons to create an actor, use a portrait, or make a token. |

## First steps in a new world

- **Players:** open the **Build a crawler** character builder to make a character (see [Player Guide](Player-Guide#making-a-crawler)).
- **GM:** decide who is in the party: right-click a crawler and choose **Add to Party**. Members get a crawler frame (see [GM Guide](GM-Guide#parties)).
- **GM:** when the world has no floor-collapse countdown, you are asked to set one (see [GM Guide](GM-Guide#time-and-timers)).
