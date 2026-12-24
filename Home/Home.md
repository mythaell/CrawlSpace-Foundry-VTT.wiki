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

Homebrew extras, each with its own switch in the **Homebrew** settings window: Personal Spaces, the Skill Creator, reward tables for loot boxes, gear sets, and the Determine Value perks at ranks 1 and 5. Two [house rules](House-Rules) are there too: Mana Recovery and Item Economy (prices, merchants and haggling).

In Foundry, the **Settings** sidebar tab has a **CrawlSpace** section under Help and Documentation, with buttons that open this wiki, the CrawlSpace Discord and the Patreon.

The optional [[CrawlSpace Atlas]] module generates mile-wide neighborhood maps and adds a minimap for players. [[CrawlSpace Bridge]] turns an official Dungeon Crawler Carl module you own into CrawlSpace entries, and [[Point Mongo Homebrew]] adds over 1,800 pieces of free community homebrew.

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
| Using house rules: mana recovery, prices, merchants | [House Rules](House-Rules) |
| Making gear sets with set bonuses | [[Gear Sets]] |
| Writing up neighborhoods and boroughs | [[Atlas Journals]] |
| Generating maps | [[CrawlSpace Atlas]] |
| Using an official module you own | [[CrawlSpace Bridge]] |
| Looking for community homebrew | [[Point Mongo Homebrew]] |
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

## License

CrawlSpace and CrawlSpace Atlas are under the **CrawlSpace Community License**, a free-use, source-available license:

- **Free to use** for yourself, your group and your community, including Game Masters who run paid games. Charge for your game, not for CrawlSpace.
- **Change it for your own use**, and send contributions to the [CrawlSpace repository](https://github.com/mythaell/CrawlSpace-Foundry-VTT).
- **Not allowed without permission:** redistributing it outside the official releases, using it in a commercial product or service, or selling or sharing modified versions.
- **Commercial use** needs a separate license: open an issue in the repository to ask.

It covers our own work only, not the game, books or community homebrew it supports. Read the full [LICENSE](https://github.com/mythaell/CrawlSpace-Foundry-VTT/blob/main/LICENSE).

## Credits

Homebrew content in the system comes from the community. Thank you to:

- **TallJustin** (Crawler #7641; Discord: justinthegiant2): the Personal Space system and its tables. See [[Personal Spaces]].
- **Taldak** (Discord: Taldak1337): the Mana Recovery house rule, first coded by **Rob** (rtwarren; Discord: bobbo_w). See [House Rules](House-Rules#mana-recovery).
- **flamepulse** (Discord: flamepulse): the Item Economy house rule, from the fan supplement *Dungeon Crawler Carl RPG: Item Economy*. See [House Rules](House-Rules#item-economy).
- **diffendice & Dungeon Anarchists**: the Homebrew Skill Flow Chart the Skill Creator follows.
- **Chorus of Sanctuary**: the 1000 Hobbies roll tables ([pointmongo.com](https://pointmongo.com)) in the Hobby Tables compendium.
- **[Point Mongo](https://pointmongo.com)** and its contributors: the community homebrew in the [[Point Mongo Homebrew]] module.
- The community **"Earth Hobbies"** sheet: the Earth Hobbies (80) table.
