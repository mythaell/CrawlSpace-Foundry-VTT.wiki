**CrawlSpace Atlas** is an optional module for the CrawlSpace system. It generates dungeon neighborhoods up to a mile across as fast Foundry scenes. It adds a full-window map editor, zones and traps, a minimap for players, and maps of whole boroughs, cities and floors.

It works with the system's [[Atlas Journals]]. Without the module, those journals still work, and the system has its own simpler [minimap](GM-Guide#the-minimap).

## Installing

Atlas isn't on Foundry's package list. In Foundry's setup, use **Install Module → Manifest URL** and paste this (Forge, Molten and other hosts take the same URL):

```
https://pub-917b59a4948e4ebf95e2153a634df574.r2.dev/tXRcwJaQ4mgwCG_dSpZ010wdS8-vRpPM/crawlspace-atlas/module.json
```

Foundry checks that URL for updates. Then turn it on in the world's **Manage Modules**.

## The Atlas tools

The GM gets an **Atlas** group in the scene controls (the dungeon icon):

- **Atlas editor**: the full-window map editor.
- **Minimap**: shows or hides the minimap.
- **Atlas Settings**: the viewed neighborhood's look and walls.
- **Adopt as Atlas map**: makes the viewed scene an Atlas map (see [Adopting your own maps](#adopting-your-own-maps)).
- **New Neighborhood**: generates a new neighborhood scene.
- **Zone area**: on a battlemap a zone links to.

Players get the minimap toggle in the token tools.

## New Neighborhood

Pick the options, **Preview** the map, then make it. In the preview, **Another seed** rolls a new map with the same options, and **Change options** goes back to the form.

![The four map kinds](images/CrawlSpace-Atlas/map-kinds.png)

*The same size and seed, one of each kind.*


| Option | Choices |
| --- | --- |
| Kind | **Dungeon** (rooms and corridors), **Town** (streets, avenues, a plaza, buildings, market squares), **Rail lines** (rail or subway lines, stations and platforms, interchanges), or **Caverns** (lumpy chambers, winding tunnels, no doors). The form shows only the options that kind uses. |
| Folder | A Foundry scene folder. Use folders for the atlas tree: floor, borough, neighborhood. |
| Size and square | Up to a mile across, with 10 ft or 5 ft squares. |
| Layout | Room density, sections (as a grid or pie slices), corridor style and length, side corridor width, room shapes and sizes, doors. |
| Look | The theme (see [Themes](#themes)), the floor and rock textures, and the sight limit. |
| Seed | The same options and seed make the same map. |

You get a Scene with the map, its walls and its doors. The scene stores only the options and seed. Every client rebuilds the same map from them, so even a mile-wide map is small.

**Atlas Settings** changes a neighborhood's look, textures and sight limit, rebuilds its walls if they and the map ever disagree, or **Regenerate…** makes a new map from the same form. Regenerating replaces the editor's changes and the walls; tokens, zones, lights and notes stay. Open it from the Atlas group, or from the neighborhood's right-click menu in the Scenes tab.

### Themes

A neighborhood is drawn in one of seven themes. Pick one in **New Neighborhood**, or change it later in **Atlas Settings**.

![The seven themes](images/CrawlSpace-Atlas/map-themes.png)

*One map, with only the theme changed.*


| Theme | Rock | Floors | Walls |
| --- | --- | --- | --- |
| Ink and Parchment | Parchment | Pale parchment | Pen-stroke hatching |
| Charcoal | Light grey | White | Hatching |
| Blueprint | Blueprint blue | White | Plain |
| Sepia Chart | Tan | Cream | A tan band |
| Deep Cavern | Grey stone | Off-white | Hatching |
| Clean Lines | White | White | Plain lines |
| Night Shift | Near black | Slate | Hatching |

### Textures

Floors and rock use the theme's colors unless you give them an image. Put images in `crawlspace-atlas/textures` in your Data folder (it is made the first time you open the settings), and they are offered by file name. **Image…** opens Foundry's file picker. One image spans a set number of squares (4 by default) and should tile seamlessly. The module ships no textures.

## The Atlas editor

Open it from the Atlas group, with **Edit Neighborhood** in a neighborhood's right-click menu, or with **Edit map** on a neighborhood journal page. It is a workspace over the whole window, separate from the scene canvas. Generated rooms and corridors can be selected, moved, copied and deleted like drawn ones.

![The Atlas editor](images/CrawlSpace-Atlas/atlas-editor.png)

1. Tools: Select, Room, Corridor, Door, Eraser, Zone, Trap, Landmark, Lights
2. Link a neighborhood journal; make the Neighborhood Map item
3. A selected room
4. The panel for the current tool or selection
5. Undo and Redo
6. Fit, Atlas Settings, View scene and Close
7. Journals sidebar


The tool strip on the left folds out to show each tool's name and key; it remembers this for each user. The panel for the current tool sits beside it. The editor follows Foundry's light or dark theme.

| Tool | Key | Does |
| --- | --- | --- |
| Select | V | Select, move, copy and delete shapes. |
| Room | R | Draw a box, round or freeform room. |
| Corridor | H | Click point by point. Width is 5 to 60 ft and can change per segment (the buttons, or `[` and `]`). |
| Door | D | Add a door. |
| Eraser | E | Erase a box or freeform area. |
| Zone | Z | Draw a zone (see [Zones](#zones-and-traps)). |
| Trap | T | Draw a trap area. |
| Landmark | K | Draw a safe room, guild or stairs. |
| Lights | L | Fill a zone with Foundry lights. |

**Drawing zones inside zones:** with the Zone, Trap or Landmark tool, dragging inside a zone draws a new one there, even when that zone is selected. Click a zone to select it, then drag its corners to reshape it, or **Alt-drag** it to move it. The Select tool moves zones too.

**Drawing aids:**

- **Snap** (S) to wall ends, middles and lines, corridor points, and lines carried from a corner.
- **Ortho** (O, or hold Shift).
- **Ctrl** makes the segment being drawn a door.

Undo and redo (Ctrl+Z, Ctrl+Y), copy, cut, paste, duplicate, and arrow-key nudges all work. Changes save by themselves a moment after you stop. Saving updates the walls that changed; walls and doors you placed by hand stay.

**Dropping onto the map:**

- Mobs, bosses and NPCs (from a journal, the sidebar or a compendium) become tokens where you drop them.
- A trap item becomes a trap zone one square across, set to that trap. Drag its corners to size it.

### Landmarks

Landmarks are **safe rooms**, **guilds**, **stairs**, and four places to search: **dumpster diving**, **salvage**, **points of interest** and **loot**. Stairs can name the scene they lead to; the GM is offered it when the party gets there. Mark a landmark **Hidden** to keep it from players, such as stairs that open after the boss falls. The GM sees it faded.

**Search places** start hidden from players. When a token walks into one, the GM gets a card. The search rolls the place's skill with the system's check, or the crawler picks a skill when none is set. It spends the place's time and can be limited to once per crawler or once per party. Then the place is marked resolved. A loot place gives the loot the GM chose for it, picked from the neighborhood journal's items (the quarter's first). Nothing goes in a room unless the GM picks it.

### Lights

Pick a zone, then where the lights go: on one wall, both walls or centered, set separately for corridors and rooms. Set the bright and dim radii and the spacing (-10 to +10). Dashed circles preview the lights. **Edit lights** opens Foundry's light sheet; every light in the zone takes what you change there, and filling again keeps it. Filling and removing can be undone.

## Adopting your own maps

Any scene with a square grid can be an Atlas map without being generated:

1. Upload your map as the scene's background.
2. Draw its walls and doors with Foundry's own wall tools.
3. Choose **Adopt as Atlas map**, from the Scenes tab's right-click menu or the Atlas group's map button on that scene.

**Rooms come from the walls**, never from the picture:

- Every closed pocket of the scene is floor, and a door splits two rooms.
- Wall ends less than half a square apart still close a room.
- A long, narrow pocket (two squares wide or less) is a corridor.
- Add, move or delete a wall and the map is worked out again a moment later.

**The whole scene is floor**, when adopting or in Atlas Settings, is for maps with no walls round the edge, such as outdoor maps or open caves. Everything inside the scene is floor, split into rooms wherever walls close them.

**The Atlas editor** opens an adopted scene over its own image:

- Select a room or corridor and pick its **Kind**: room (what Place Mobs fills), corridor, main corridor (what a city's map shows) or not floor. The choice stays when the walls change. **Forget hand-set rooms** in Atlas Settings clears them.
- The Room, Corridor and Eraser tools add or carve floor where the walls can't say, such as an open courtyard. They never touch the walls.
- There is no Door tool, because an adopted scene's walls and doors are always Foundry's own.
- Zones, traps, landmarks, Lights, dropped mobs, the journal pane, Quarter zones and Place Mobs work as on a generated map.

**What an adopted map gets:**

- the minimap;
- every automated sense (Acute Ears, Find Crawler, Find Trap, Hide in Shadows, Pathfinder, Ping);
- zones and their battlemaps, traps and landmarks;
- the Neighborhood Map item;
- Borough Field Guides;
- a place on borough, city and higher maps.

**What it doesn't get:**

- Atlas tiles and textures, since the scene keeps its own image;
- New Neighborhood, Regenerate and Rebuild walls;
- town districts and rail stations.

**Stop using as Atlas map**, in the right-click menu or Atlas Settings, only forgets the Atlas's own data. Walls, zones, traps, landmarks, lights and tokens stay.

## Rooms

The **Rooms** panel on the right of the editor lists every room in the neighborhood. While it is open, each room's number shows on the map. The numbers show only in the editor, never on the scene, and they stay the same when rooms are edited.

Each room has a card with:

- its type: empty, mob encounter, boss, NPC encounter, trap, loot or special;
- a description;
- a lock, so Configure Rooms leaves it alone;
- what is in it, such as "2 defeated · Cleared".

The panel can filter rooms by type. A GM-only **Room Key** page in the neighborhood journal lists the rooms.

### Configure Rooms

**Configure Rooms** at the top of the panel assigns room types:

- **Rooms:** which rooms to include, written as a list such as `1-10, 15, 17, 21-23`, or `all`.
- **Room types:** weights for each type.
- **Landmarks:** the boss room, safe rooms per quarter, tutorial guilds, and stairs, placed beside the boss room or at random.
- **Search places:** the share of dumpster places.
- **Quarters:** each quarter can have its own settings.

**Preview** shows the result, **Shuffle** rolls again, and **Undo** puts the rooms back as they were. Safe rooms, guilds and stairs you placed by hand are kept and counted.

### Generators

At the top of the Rooms panel:

- **Place mobs** (see [Placing mobs](#placing-mobs)). With rooms configured, it fills the mob rooms, puts the boss in the boss room, and puts each NPC once in the NPC rooms.
- **Place traps** reads each quarter's traps from the neighborhood journal. It places them in the trap rooms, or at random when no rooms are configured. Each trap's size and weight can be set, and are remembered for the map.
- **Grinding zones** (see below).

### Grinding zones

**Grinding zones** lists each quarter's zones. **Draw zone** draws one in the editor, or click a zone already there, then name it. When crawlers grind, the system's [Grinding window](GM-Guide#grinding) lists the zones and shows how much of each is cleared. The GM picks the zones used and clears each one:

- **fully**: every mob in it is marked defeated;
- **partly**: a percentage of its rooms, nearest the crawlers first, room by room, so you can see how many rooms are left.

The chat summary says what was cleared.

## Zones and traps

Zones and traps are Foundry **Regions**:

- **Zones** (*Atlas Zone* behavior): when a player's token walks in, the players can be told the zone's name. The GM gets its notes and its battlemap, with buttons to view the battlemap or move everyone there.
- **Traps** (*Atlas Trap* behavior): when a token steps in, the GM is told who and which trap item it is. The card waits until the token actually gets there, not when its move is made.

**Find Trap** shows traps on a player's minimap within 5 ft (10 ft from Rank 10, 15 ft from Rank 15). The GM's minimap shows every trap.

- The first time a trap shows on a player's minimap, a chime plays.
- Once found, a trap stays on every player's minimap, wherever the crawler who found it goes.
- From Rank 5, a crawler's move stops where a trap comes into view, with a warning: the square before the trap at Rank 5, two squares before at Rank 10, three at Rank 15. The warning comes when the token stops there. The next move goes on. Each trap stops a crawler once.

## Linking a neighborhood journal

The book button in the editor links the map to a neighborhood journal, or opens the linked journal over the editor so you can drag its mobs and traps onto the map. You can also link it with **Neighborhood map** on the journal's Quarters tab.

Linking opens **Quarter zones**: for each quarter, choose its zone from a list, or press the crosshair to draw it or click it in the editor. A quarter's zone takes the quarter's name and its generic battlemap.

### Placing mobs

**Place mobs** (the skull button in the editor, or in Quarter zones) fills rooms in each quarter's zone with mobs from that quarter's mob list, picked by weight:

If it can't place any, a message says what is missing (quarters, zones or mobs), for which quarters, and where to add it.

- with rooms configured (see [Configure Rooms](#configure-rooms)), only mob encounter rooms are filled;
- each room gets one kind of mob, or, with **Mix different mobs in each room** ticked, each mob is picked by weight on its own, so brutes, hooligans and shamans can share a room. **Mobs per room** is either random (two to five), or a threat from the system's [Encounter Tuner](GM-Guide#encounter-tuner): as many as a fight of that threat needs for the party's size (fewer if the room is too small);
- choose the quarters and the share of rooms to fill;
- rooms you drew or changed in the Atlas editor are filled like generated ones, and deleted rooms are not;
- each mob takes squares of its own token size inside its room, so big mobs don't overlap or cross walls, and squares under existing tokens count as taken;
- bosses are left out, and so are safe rooms (a safe room landmark, or a zone named "Safe Room");
- compendium mobs are imported once, into an *Atlas Mobs* actor folder.

Placing again can first remove the mobs placed before in those quarters. **Remove placed mobs** clears every mob it placed. Tokens you placed by hand stay.

### The Neighborhood Map item

**Neighborhood Map item** (the map button in the editor, or **Make the Neighborhood Map item** in the journal) makes *Neighborhood Map; [Name]*. It is a loot item whose picture is the whole neighborhood, with the quarters named and the landmarks marked. Hidden landmarks are left off. Making it again redraws it.

A player whose actor carries it sees the whole neighborhood on the minimap, and the scene as explored ground. Tokens still show only where they can be seen.

## The minimap

The minimap is a round blue radar, centered on your token. The GM can turn it off for everyone on a scene: tick **Hide the minimap** on the **Basics** tab of the scene's configuration.

![The enlarged minimap](images/CrawlSpace-Atlas/minimap-large.png)

1. Crawlers
2. Pets and mounts
3. Hostile mobs
4. See-through
5. Center on your token
6. Close
7. Scale


**What players see:**

- what the party has explored and sees now;
- their own tokens, and creatures they can see;
- crawlers within **Find Crawler** range;
- safe rooms, through the fog;
- stairs and guilds once explored, or through the fog with the Neighborhood Map;
- the dead, as black Xs.

Tokens show with the system's [minimap markers](GM-Guide#the-minimap): hostile, neutral, crawlers, pets, minions, non-residents such as hunters and tourists, revealed Elites, important NPCs and gods each look different.

**What skills and items add:**

- **Pathfinder** shows a larger area for each Rank, and guilds through the fog. From Rank 5 it shows stairwells through the fog too; the first time it finds one, a chat card to that player says how far it is and which way, by the clock. From Rank 10, the eye button beside the center button makes the minimap **see-through**: only paths, creatures and icons over the scene. The GM always has it.
- **Acute Ears** shows creatures within 10 ft per Rank, whether seen or not. From Rank 5, hovering one says its size (Tiny, Small, Petite, Medium…), and what it is if you've seen its kind before.
- **Hide in Shadows** keeps a still crawler off other crawlers' minimaps. It shows while it moves, and for a minute after.
- **Ping**, when cast, reaches 1,000 m plus 500 m per 10 INT. Each wall or door in a direction halves its reach that way. It doesn't reach crawlers or hostile mobs.
  - A chat card to the caster, with a ping sound, lists what answered by distance and clock direction (12 o'clock is up the map). Answers within 20 ft of each other are grouped. From Rank 3 the card names them.
  - For a minute, they show as yellow rings on the minimap, even past its edge, and a pulsing ring on the scene marks where each one stood, even in the fog.
  - On the GM's screen, each token it affected (hidden ones too) glows for 30 seconds, or until the GM selects it.
- **Neighborhood Map** holders also see the neighborhood's hostile mobs.
- **Borough Field Guide** holders can hover a quarter of any neighborhood in that borough to read its mobs and their levels. It lifts no fog.

**Using it:**

- Hover a dot to see its name and kind.
- Scroll to zoom, and drag to move it.
- Click it to open it large in the middle of the screen. There you can drag, zoom, and click a spot to look there on the scene. Escape or a click outside closes it.
- The crosshair button, or **Home**, centers the view on your token. The GM's goes to the selected tokens, or the party.

The GM sees everything.

**On a battlemap** a zone links to, the minimap still shows the neighborhood, with the battlemap placed inside its zone. If the battlemap has blank margins, view it and use the Atlas group's **Zone area** tool to draw the part the zone stands for.

**Fog edges** are smooth: explored fog on atlas scenes is kept at 8,192 px across where the graphics card allows, and the minimap softens its fog edge. Walls hug the drawn wall line, so sight never slips onto the hatching. Older maps get the tighter walls when you rebuild their walls (**Atlas Settings → Rebuild walls**) or regenerate them.

**Players' zoom** is limited on atlas scenes, by the **Player view limit (ft)** setting (500 ft across by default; 0 turns it off). The minimap is how they see farther. The GM isn't limited, and battlemaps aren't either. Raising the limit again gives players back the zoom they had, unless they've zoomed since.

## Borough, City, Province, Country and Floor Maps

A borough page gets a **Borough Map** button, and the GM also gets **Edit Borough Map**. City, province, country and floor pages get the same for their tier.

**In the editor:**

- drag the region's parts from the list onto the board;
- drag them into place, and turn them with the round handle (Shift snaps to 15°) or the rotation field;
- Delete takes one off.

A borough's parts are its neighborhoods that have atlas maps. A city's parts are boroughs, a province's are cities, and so on; any tier can also hold smaller ones. A part that is a region is drawn as it is laid out on its own map, so lay out the boroughs first, then the city, and so on up. Everything is drawn in feet, in one style that the GM picks in the editor. City maps and above show each neighborhood's main corridors only.

**Getting around:** the header has a button up to each larger map, and double-clicking a part opens its own map. Hovering names the parts under the pointer.

**Who sees it:** the GM, and players carrying a borough's **Field Guide** (its item has the button too). They can open that borough's map and every map above it, but see only the boroughs whose guides they carry. Each neighborhood shows as far as its scene's fog has been explored. A scene without token vision, or one whose Neighborhood Map they carry, shows whole.

It is a picture for reference: no walls and no tokens.

**The editor** has its options down the left, and a **Journals pane** down the right: a copy of Foundry's journal directory, so you can make, search and open journals without leaving the map. It folds away to a thin strip. The neighborhood editor has the pane too.

### Zones on region maps

In **Edit**, **Draw zone** marks any part of the map: click each corner, then click the first corner, double-click or press Enter to close it. Backspace takes back a corner and Escape stops. Drag a corner to move it; Delete removes the zone (its journal stays).

- **Make a journal** for a zone: a part journal one tier down (on a borough's map, a neighborhood journal; on a city's, a borough journal; and so on). It is listed on the map's page like any other part.
- **Or link** an existing part journal that has no map yet: pick it from the list, or drag it from the Journals pane onto the zone.

Click a zone to pick it, and double-click one with a journal to open it.

### Town plans

On a borough's, city's, province's or country's map, **Edit** has a **Town plan** section with **Generate a town**. It draws districts round a market square, a wall with towers and gates, streets and roads, buildings standing on a shadow to the south, furrowed fields with their farmhouses round the town, and forests as one inked canopy with cloud-shaped trees, in the map's own style.

- **Size:** small (1 to 3 districts, for a borough), medium (4 to 6) or large (7 to 10, for a city or country). **District size** is a quarter mile, half a mile or a mile.
- **Show** each building, or the lots they stand on.
- **River:** none, through the town (streets cross on bridges), along its edge, or out in the country.
- Tick off walls, the market square, roads, farms, forests, or everything outside the walls. **Ruins** brings most buildings down, breaks the rest and the walls, and lets the farms grow wild.
- **Another town** draws a new one with the same settings. The crosshair moves it to the middle of what's placed, and the bin removes it.
- Click a district to pick it, then **Make neighborhood journal** (on a city's map, a borough journal, and so on). Its name shows on the district; double-click the district to open it.

Neighborhoods and boroughs are drawn over the town.

## Rail line maps

A region's map has a **Lines** button for its rail line map. As GM, click **Edit lines**:

- **Add a line**, name it, and pick its colour. Tick **Named train** for a train that runs its own route over other lines' tracks, or **Loops back** for a circuit.
- Type the **stops** in order: `70-82` is every station from 70 to 82, `10-30*5` counts by 5, and `1*3+` counts on by 3 until just before the next stop. Stations with the same number on different lines are the same station.
- Or pick **Random stops**: how many, between which two numbers.
- **Auto layout** lays out every line again; press it again for another layout. Drag a station to move it, and right-click it to let the map place it again.
- Set the train's timings and **Start now**. The train runs on the game clock, so everyone sees it in the same place.
- Under **Engineer's map**, **Make the map item** for the players, and drag it from the panel onto a character. Drop a journal on the panel to add the map to it as a page. Clicking the picture opens the live map with the train on it.

## Settings

| Setting | Scope | Default |
| --- | --- | --- |
| Show the minimap | Each user | On |
| Player view limit (ft) | World | 500 |
| Skills: Acute Ears | World | On |
| Skills: Find Crawler | World | On |
| Skills: Find Trap | World | On |
| Skills: Find Trap stops movement | World | On |
| Skills: Hide in Shadows | World | On |
| Skills: Pathfinder | World | On |
| Skills: Ping | World | On |
| Skills: show the GM who a Ping affected | World | On |

Each **Skills** switch turns off the Atlas's handling of that skill: off, the Atlas treats it as Rank 0.

## From a macro

```js
game.modules.get('crawlspace-atlas').api.openBoroughMap(regionPageOrUuidOrGuideItem, { edit })
```
