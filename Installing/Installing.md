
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
| CrawlSpace Homebrew | Homebrew Items | Homebrew items, including 72 backgrounds, Misc. Junk and tier-1 crafting tables |
| CrawlSpace Homebrew | Personal Space Upgrades | Upgrades, attachments, levels, guild services and coupons for [[Personal Spaces]] |
| CrawlSpace Homebrew | Personal Space Tables | Roll tables for space upgrades, crafting tables, weird amenities and housing rewards |
| CrawlSpace Homebrew | Hobby Tables | Earth Hobbies (80) and 1000 Hobbies roll tables |
| CrawlSpace Rules | Actions | Common actions to drag onto a crawler's Actions table |
| CrawlSpace Rules | Interrupt Actions | Common interrupt actions |

To leave the six homebrew compendiums out of a world, turn off **Homebrew compendiums** in the system settings. The world reloads. Each homebrew feature also has its own switch (see [GM Guide](GM-Guide#settings)).

The published game content (book skills, spells, items, races, classes and so on) is **not** included. It belongs to the books' publisher. Bring in your own content, import it from the CrawlSpace app (see [[Importing from CrawlSpace]]), or bring over an official module you own with [[CrawlSpace Bridge]].

## Optional modules

These modules aren't on Foundry's package list. Install each one with **Install Module → Manifest URL** in Foundry's setup (Forge, Molten and other hosts take the same URL).

| Module | Adds |
| --- | --- |
| **CrawlSpace Atlas** | Generated neighborhood maps, the Atlas editor, zones and traps, a minimap for players, and borough-to-floor maps. See [[CrawlSpace Atlas]]. |
| **CrawlSpace Bridge** | Turns an official Dungeon Crawler Carl module you own into CrawlSpace entries in your world. See [[CrawlSpace Bridge]]. |
| **CrawlSpace: Point Mongo Homebrew** | Over 1,800 pieces of community homebrew that keep themselves up to date. Free. See [[Point Mongo Homebrew]]. |
| **CrawlSpace: Game Content** | Compendiums of the game's content: skills, spells, items, mobs, NPCs and lore. It holds the books' text, so it is private. |
| **CrawlSpace: Bestiary** | The game's creature portraits and stat blocks, as a source in the system's [bestiary](GM-Guide#bestiary). |

### CrawlSpace Atlas

Paste this into **Manifest URL**:

```
https://pub-917b59a4948e4ebf95e2153a634df574.r2.dev/tXRcwJaQ4mgwCG_dSpZ010wdS8-vRpPM/crawlspace-atlas/module.json
```

### CrawlSpace Bridge

You need your own copy of an official Dungeon Crawler Carl module. Paste this into **Manifest URL**:

```
https://github.com/mythaell/CrawlSpace-Content-Bridge/releases/latest/download/module.json
```

### Point Mongo Homebrew

Paste this into **Manifest URL**:

```
https://mythaell.github.io/CrawlSpace-Point-Mongo/module.json
```

### Game Content and Bestiary

These two hold material from the books, so their manifest URLs are only given to people who own the books. To get them, send a Discord DM to the system's author, **.mythael**, with proof that you bought the source material: a receipt or the purchase's confirmation email. Leave your username showing if you can, and black out all other personal information.

> **Note:** the Bestiary module's creature art is AI-generated.

### Third-party modules that work with CrawlSpace

These are on Foundry's own package list. Install them from **Add-on Modules → Install Module**.

| Module | What CrawlSpace does with it |
| --- | --- |
| **Automated Animations** and **JB2A - Jules&Ben's Animated Assets** (the free version) | Animations for CrawlSpace's weapons, attack skills and spells are set up for you when the GM loads the world. See [Automation](Automation#animations). |
| **Sequencer** and **JB2A** (free or Patreon) | Puddle Jumper's teleport: travellers vanish and reappear. |

## First steps in a new world

- **Help is in the Settings tab.** Foundry's **Settings** sidebar has a **CrawlSpace** section under Help and Documentation, with buttons for this wiki, the CrawlSpace Discord and the Patreon.

  ![The CrawlSpace section of the Settings tab](images/Installing/settings-links.png)

- **Players:** open the **Build a crawler** character builder to make a character (see [Player Guide](Player-Guide#making-a-crawler)).
- **GM:** decide who is in the party: right-click a crawler and choose **Add to Party**. Members get a crawler frame (see [GM Guide](GM-Guide#parties)).
- **GM:** when the world has no floor-collapse countdown, you are asked to set one (see [GM Guide](GM-Guide#time-and-timers)).
