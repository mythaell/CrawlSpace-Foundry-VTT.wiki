# CrawlSpace for Foundry VTT

CrawlSpace is a game system for **Foundry Virtual Tabletop V14**. It covers:

- health slots and shield slots;
- ranked skills and spells;
- typed damage with resistances, vulnerabilities and immunities;
- the standard debuffs;
- five-phase Mob/Crawler combat.

It also brings in the tools from the CrawlSpace app:

- party frames with kill counts, and a party screen with quests;
- upkeep and advancement, time and countdowns, grinding;
- crawler awards and loot boxes;
- crafting, with recipes and GM-judged experiments;
- a bestiary, an encounter tuner, and the leaderboard;
- a character builder and a token maker;
- boss battles, vehicles, races and chases;
- journals for neighborhoods, boroughs and everything up to floors.
- pets that level and are tamed, mounts you ride, minions you command;
- ammunition, scrolls, on-use gear abilities and gear swaps from the hotlist;
- races and classes whose benefits work by themselves, with choices and subraces;
- animations through the Automated Animations module.

Most of the bookkeeping runs on its own: see [[Automation]] for what is automated and how to turn each part off.

Homebrew extras, each with its own switch in the settings: Personal Spaces, the Skill Creator, reward tables for loot boxes, gear sets, and the Determine Value perks at ranks 1 and 5.

The optional [[CrawlSpace Atlas]] module generates mile-wide neighborhood maps and adds a minimap for players.

## Start here

| If you are… | Read |
| --- | --- |
| Setting up a world | [[Installing]] |
| A player | [[Player Guide]] and [[Character Sheet]] |
| Running combat | [[Combat]] |
| Looking after pets, mounts or minions | [Pets, Mounts and Minions](Pets-Mounts-and-Minions) |
| Wondering what runs by itself | [[Automation]] |
| The GM | [[GM Guide]] |
| Running a boss fight | [[Boss Battles]] |
| Looking at the party, or writing quests | [[Party Screen]] |
| Crafting items | [[Crafting]] |
| Running personal spaces | [[Personal Spaces]] |
| Pricing items, or using Determine Value | [[Item Value]] |
| Making gear sets with set bonuses | [[Gear Sets]] |
| Writing up neighborhoods and boroughs | [[Atlas Journals]] |
| Generating maps | [[CrawlSpace Atlas]] |
| Writing buffs, debuffs or item effects | [[Effects and Rules]] |
| Writing damage or healing formulas | [[Damage Formulas]] |
| Bringing characters or parties over from the app | [[Importing from CrawlSpace]] |
| Writing macros | [[Macros and API]] |
| Working on the system itself | [[Development]] |

## Rounding

Every roll and result rounds **down**: split damage, half damage, percentages and derived stats.

## Where Foundry does it already

The system uses Foundry's own tools wherever they work the same way:

- **Combat:** the Combat tracker.
- **Effects:** Active Effects.
- **Content:** compendiums for content and RollTables for tables.
- **Macros:** the macro hotbar.
- **Time:** the world clock.
- **Areas:** Regions.

CrawlSpace adds to them where its rules differ. For example, "next turn" moves through the five phases instead of initiative order.

## Credits

Homebrew content in the system comes from the community. Thank you to:

- **TallJustin** (Crawler #7641; Discord: justinthegiant2): the Personal Space system and its tables. See [[Personal Spaces]].
- **diffendice & Dungeon Anarchists**: the Homebrew Skill Flow Chart the Skill Creator follows.
- **Chorus of Sanctuary**: the 1000 Hobbies roll tables ([pointmongo.com](https://pointmongo.com)) in the Hobby Tables compendium.
- The community **"Earth Hobbies"** sheet: the Earth Hobbies (80) table.
