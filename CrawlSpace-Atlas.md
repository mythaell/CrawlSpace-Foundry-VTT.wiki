**CrawlSpace Atlas** is an optional module for the CrawlSpace system. It generates dungeon neighborhoods up to a mile across as fast Foundry scenes. It adds a full-window map editor, zones and traps, a minimap for players, and maps of whole boroughs, cities and floors.

It works with the system's [[Atlas Journals]]. Without the module, those journals still work, and the system has its own simpler [minimap](GM-Guide#the-minimap).

## Installing

Atlas isn't on Foundry's package list. Ask the system's author for its manifest URL, then use **Install Module → Manifest URL** in Foundry's setup (Forge, Molten and other hosts take the same URL). Foundry checks that URL for updates. Then turn it on in the world's **Manage Modules**.

## The Atlas tools

The GM gets an **Atlas** group in the scene controls (the dungeon icon):

- **Atlas editor**: the full-window map editor.
- **Minimap**: shows or hides the minimap.
- **Atlas Settings**: the viewed neighborhood's look and walls.
- **New Neighborhood**: generates a new neighborhood scene.
- **Zone area**: on a battlemap a zone links to.

Players get the minimap toggle in the token tools.

## New Neighborhood

Pick the options, **Preview** the map, then make it. In the preview, **Another seed** rolls a new map with the same options, and **Change options** goes back to the form.

| Option | Choices |
| --- | --- |
| Kind | **Dungeon** (rooms and corridors), **Town** (streets, avenues, a plaza, buildings, market squares), **Rail lines** (rail or subway lines, stations and platforms, interchanges), or **Caverns** (lumpy chambers, winding tunnels, no doors). The form shows only the options that kind uses. |
| Folder | A Foundry scene folder. Use folders for the atlas tree: floor, borough, neighborhood. |
| Size and square | Up to a mile across, with 10 ft or 5 ft squares. |
| Layout | Room density, sections (as a grid or pie slices), corridor style and length, side corridor width, room shapes and sizes, doors. |
| Look | The theme, the floor and rock textures, and the sight limit. |
| Seed | The same options and seed make the same map. |

You get a Scene with the map, its walls and its doors. The scene stores only the options and seed. Every client rebuilds the same map from them, so even a mile-wide map is small.

**Atlas Settings** changes a neighborhood's look, textures and sight limit, rebuilds its walls if they and the map ever disagree, or **Regenerate…** makes a new map from the same form. Regenerating replaces the editor's changes and the walls; tokens, zones, lights and notes stay. Open it from the Atlas group, or from the neighborhood's right-click menu in the Scenes tab.

### Textures

Floors and rock use the theme's colors unless you give them an image. Put images in `crawlspace-atlas/textures` in your Data folder (it is made the first time you open the settings), and they are offered by file name. **Image…** opens Foundry's file picker. One image spans a set number of squares (4 by default) and should tile seamlessly. The module ships no textures.

## The Atlas editor

Open it from the Atlas group, or with **Edit Neighborhood** in a neighborhood's right-click menu. It is a workspace over the whole window, separate from the scene canvas. Generated rooms and corridors can be selected, moved, copied and deleted like drawn ones.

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

**Drawing aids:**

- **Snap** (S) to wall ends, middles and lines, corridor points, and lines carried from a corner.
- **Ortho** (O, or hold Shift).
- **Ctrl** makes the segment being drawn a door.

Undo and redo (Ctrl+Z, Ctrl+Y), copy, cut, paste, duplicate, and arrow-key nudges all work. Changes save by themselves a moment after you stop. Saving updates the walls that changed; walls and doors you placed by hand stay.

**Dropping onto the map:**

- Mobs, bosses and NPCs (from a journal, the sidebar or a compendium) become tokens where you drop them.
- A trap item becomes a trap zone one square across, set to that trap. Drag its corners to size it.

### Landmarks

Landmarks are **safe rooms**, **guilds** and **stairs**. Stairs can name the scene they lead to; the GM is offered it when the party gets there. Mark a landmark **Hidden** to keep it from players, such as stairs that open after the boss falls. The GM sees it faded.

### Lights

Pick a zone, then where the lights go: on one wall, both walls or centered, set separately for corridors and rooms. Set the bright and dim radii and the spacing (-10 to +10). Dashed circles preview the lights. **Edit lights** opens Foundry's light sheet; every light in the zone takes what you change there, and filling again keeps it. Filling and removing can be undone.

## Zones and traps

Zones and traps are Foundry **Regions**:

- **Zones** (*Atlas Zone* behavior): when a player's token walks in, the players can be told the zone's name. The GM gets its notes and its battlemap, with buttons to view the battlemap or move everyone there.
- **Traps** (*Atlas Trap* behavior): when any token steps in, the GM is told who and which trap item it is. Traps show on the GM's minimap, and on a player's within their **Find Trap** range.

## Linking a neighborhood journal

The book button in the editor links the map to a neighborhood journal, or opens the linked journal over the editor so you can drag its mobs and traps onto the map. You can also link it with **Neighborhood map** on the journal's Quarters tab.

Linking opens **Quarter zones**: for each quarter, choose its zone from a list, or press the crosshair to draw it or click it in the editor. A quarter's zone takes the quarter's name and its generic battlemap.

### Placing mobs

**Place mobs** (the skull button in the editor, or in Quarter zones) fills rooms in each quarter's zone with mobs from that quarter's mob list, picked by weight:

- each room gets one kind of mob, two to five of them;
- choose the quarters and the share of rooms to fill;
- bosses are left out, and so are safe rooms (a safe room landmark, or a zone named "Safe Room");
- compendium mobs are imported once, into an *Atlas Mobs* actor folder.

Placing again can first remove the mobs placed before in those quarters. **Remove placed mobs** clears every mob it placed. Tokens you placed by hand stay.

### The Neighborhood Map item

**Neighborhood Map item** (the map button in the editor, or **Make the Neighborhood Map item** in the journal) makes *Neighborhood Map; [Name]*. It is a loot item whose picture is the whole neighborhood, with the quarters named and the landmarks marked. Hidden landmarks are left off. Making it again redraws it.

A player whose actor carries it sees the whole neighborhood on the minimap, and the scene as explored ground. Tokens still show only where they can be seen.

## The minimap

The minimap is a round blue radar, centered on your token.

**What players see:**

- what the party has explored and sees now;
- their own tokens, and creatures they can see;
- crawlers within **Find Crawler** range;
- safe rooms, through the fog;
- stairs and guilds once explored (or through the fog with **Pathfinder** or the Neighborhood Map);
- the dead, as red Xs.

**What skills and items add:**

- **Pathfinder** shows a larger area for each Rank.
- **Acute Ears** shows nearby creatures whether seen or not. From Rank 3, hovering one says its size, and what it is if you've seen its kind before.
- **Hide in Shadows** keeps a still crawler off other crawlers' minimaps. It shows while it moves, and for a minute after.
- **Ping**, when cast, shows the creatures it answers as yellow rings for a minute, even past the minimap's edge.
- **Neighborhood Map** holders also see the neighborhood's hostile mobs.
- **Borough Field Guide** holders can hover a quarter of any neighborhood in that borough to read its mobs and their levels. It lifts no fog.

**Using it:**

- Hover a dot to see its name and kind.
- Scroll to zoom, and drag to move it.
- Click it to open it large in the middle of the screen. There you can drag, zoom, and click a spot to look there on the scene. Escape or a click outside closes it.
- The crosshair button, or **Home**, centers the view on your token. The GM's goes to the selected tokens, or the party.

The GM sees everything.

**On a battlemap** a zone links to, the minimap still shows the neighborhood, with the battlemap placed inside its zone. If the battlemap has blank margins, view it and use the Atlas group's **Zone area** tool to draw the part the zone stands for.

**Players' zoom** is limited on atlas scenes, by the **Player view limit (ft)** setting (500 ft across by default; 0 turns it off). The minimap is how they see farther. The GM isn't limited, and battlemaps aren't either.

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

### Town plans

On a borough's or city's map, **Edit** has a **Town plan** section with **Generate a town**. It draws districts round a market square, a wall with towers and gates, streets and roads, blocks of buildings, farms, forests and trees, in the map's own style.

- Choose the size (village to metropolis) and the district size (a quarter mile, half a mile or a mile).
- Tick off walls, the market square, roads, farms, forests, or houses outside the walls.
- **Another town** draws a new one with the same settings. The crosshair moves it to the middle of what's placed, and the bin removes it.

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

## From a macro

```js
game.modules.get('crawlspace-atlas').api.openBoroughMap(regionPageOrUuidOrGuideItem, { edit })
```
