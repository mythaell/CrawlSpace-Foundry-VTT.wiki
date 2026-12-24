**CrawlSpace Bridge** is an optional module for GMs who own an official Dungeon Crawler Carl module for Foundry. It reads your own copy and turns what's in it into working CrawlSpace entries in your world: mobs, skills, spells, races and classes, items, maps, journals, roll tables and more.

It's unofficial: not made or endorsed by the publisher of those modules. It contains none of their entries or art. The text, dice and pictures come from your copy.

## Installing

You need Foundry V14, the CrawlSpace system 0.9.9.56 or newer, and your own copy of a Dungeon Crawler Carl module.

In Foundry's setup, open **Add-on Modules → Install Module** and paste this into **Manifest URL** (Forge, Molten and other hosts take the same URL):

```
https://github.com/mythaell/CrawlSpace-Content-Bridge/releases/latest/download/module.json
```

Foundry checks that URL for updates. Then turn on **CrawlSpace Bridge** in the world's **Manage Modules**.

Install the official module on the same server too, so its pictures can load. It doesn't have to be turned on.

## Importing a module

1. As the GM, open **Game Settings → Configure Settings → CrawlSpace Bridge** and choose **Import a Module**.
2. Pick the module with **Pick a Zip** or **Pick a Folder** (its folder in Foundry's `Data/modules`). You can pick more than one. The window lists the official modules on your server, but Foundry doesn't let a CrawlSpace world open them directly.
3. Look over **What will happen**, then choose **Import**.
4. **Reload Foundry** before you play, so the character builder and loot find the new entries.

The files are read on your computer. Your browser may ask to "upload" the folder, but nothing is uploaded, and the module itself is never changed.

The window sorts every entry before anything is written:

| Shown as | What happens |
| --- | --- |
| **New** | Added to the bridge's own compendiums. |
| **Updated** | Replaced: you imported it before, haven't changed it, and the module now has something newer or fuller. |
| **Unchanged** | Nothing. |
| **Changed by you** | Kept as it is, unless you tick the box and confirm. Pictures you chose are kept either way. |
| **Already have**, **Similar name** | Left out, because another compendium has it. Tick the box to import a separate copy anyway. |
| **In both modules** | Only the fuller copy is imported. |

When it finishes, **To check by hand** lists entries where the module leaves something out or has a rule that can't be automated.

## Where everything goes

Imported entries are in the **Imported Modules** folder of the Compendium tab.

- **Players can see** what they choose from when making a crawler: Skills, Spells, Races and Classes, Backgrounds, and Pets.
- **The rest is hidden** until you share it: right-click a compendium and choose **Configure Ownership**.

After the reload, CrawlSpace uses the entries like any others:

- **Character builder:** it offers the imported backgrounds, skills, spells, races and classes.
- **Achievements:** each gives the loot box its text names, sealed and ready to open.
- **Pets and mounts:** their roles, special abilities and upgrades are items you drop on a pet or mount.
- **Ready-made crawlers:** drag one into the Actors tab to play it.

## Maps, journals and roll tables

- **Maps** keep their walls and picture, with 5 ft squares. Drag one into the Scenes tab and its mobs come with it, already placed. Import the mobs first.
- **Links** in journals and tables lead to the CrawlSpace entries. A link to something you didn't import is plain text until you import it.
- **Pictures** aren't copied. They load from the official module's folder, so keep it installed on the server.

## Official pictures

Two settings control the module's portraits and tokens:

| Setting | Does |
| --- | --- |
| **Official pictures** | Shows them on imported entries and on mobs that have no picture (the default), on every mob the module has a picture for, or not at all. Changing it puts back what was there before. |
| **Replace pictures you chose** | Also puts them over pictures you picked yourself. Off by default, and it asks first. |

## Updating

When an official module you imported is updated on the server, the GM gets a notice. Open **Import a Module** and pick the module again: only what's new or changed is written.

## Problems

- **"Isn't a Dungeon Crawler Carl module":** pick the official module's own zip or folder.
- **Maps or journals have no pictures:** install the official module on this server.
- **A map came in without some mobs:** import the module's mobs, then drag the map in again.
- **The builder doesn't show the new entries:** reload Foundry.
- **Something came out wrong:** [open an issue](https://github.com/mythaell/CrawlSpace-Content-Bridge/issues) with the entry's name. Please don't paste the book's text.
