# Architektur – Rettungsplan für FreeGEOS

Ein Modul `Rettungsplan/rettpl.goc` (Typen, Klassen, globaler
Zustand, Programm- und Dokumentobjekte, Oberfläche) mit den
eingebundenen `.goh`-Dateien je Aufgabe: `gdraw`/`gplan`
(Oberfläche GeoDraw bzw. Menü und Leiste „Plan“), `gbar`
(Werkzeuggruppen), `gdoc` (Dokument, Lineale, Drucken), `gmath`
(Millimeter ↔ Punkte, Zahlen als Text), `gobj` (Zeichenobjekte
erzeugen und wiederfinden), `gsym` (Katalog der Zeichen,
Bauteile und Einrichtung), `gzeich` (Polygone der
Sicherheitszeichen, erzeugt von `tools/make_zeichen.py`),
`garea` (Räume: Fläche, Name, Fluchtfläche; ganzer Plan),
`gframe` (Planrahmen, Legende, Prüfung), `gtool` (Werkzeuge:
Maus, Fangen, Vorschau), `gcmd` (Befehle aus Menü, Leiste und
Dialogen), `gicon`/`glogo` (Symbole und Logo).

Das Zeichenblatt ist ein GrObjBody der GrObj-Bibliothek; alle
Teile sind gewöhnliche Zeichenobjekte. Eine Marke im
Linienattribut (`MARK_…`, Gehrungsgrenze) sagt, was ein Objekt
ist; Wände liest `CollectPlanWalls()` jedes Mal frisch vom
Blatt. Gerechnet wird in ganzen Millimetern, auf dem Blatt in
Punkten mit 16 Bit Nachkomma. Die englische Ausgabe
„Escape Plan“ erzeugt `tools/make_englisch.py` aus demselben
Quelltext.

## Glossar sprechende Namen 1.1.1

Regel wie beim Küchenplaner 1.0.1 (Johannes, 27.12.2026:
Planer-Engine-Glossar auf die Geschwister übertragen,
Verhalten unverändert):

1. **Typen sagen, was sie sind, Felder sagen, was sie
   enthalten** (`Wall{start, end, direction, length,
   thickness}`, `CatalogPiece{category, widthCm, depthCm,
   elements, signChunk}`, `PlanElement{kind, x1…y2, fill}`).
2. **Lokale Namen sagen ihre Rolle in dieser Funktion**
   (`object`, `wall`, `center`, `textEnd`, `memoryHandle`).
   Kurzes `i`/`j`/`x`/`y` in engen Schleifen und Koordinaten
   (`FixedPoint.x/y`, `PlanElement.x1…y2`) darf bleiben.
3. **Nicht anfassen:** Ressourcen-/Token-Namen (`RETP`,
   `RETD`, Hersteller-ID 16506), UI-Objektnamen, sichtbare
   Texte außer der Versionsnummer, gespeicherte
   Dokumentdaten (Markenwerte, Katalognummern,
   Instanzvariablen `GBI_…`/`GVI_…`/`GBRI_…`).
   String-Literale bleiben bytegleich (geprüft, einzige
   Änderung „Version 1.1.1“).
4. **Kommentare mit umbenennen**, wo sie alte Namen nennen.
5. **Beweis:** Menübuchstaben-Test grün, DE/EN NC/EC 0
   Compiler-Warnungen und gleiche `.geo`-Größen wie 1.1,
   Basebox Alt-Plan/Kernfunktionen/Info/F1, Johannes-Retest
   vor Upload.

### Planer-Engine – vom Küchenplaner übernommen

| Bereich | alt → neu |
|---|---|
| Typen | `FPt` → `FixedPoint`, `GhostLine` bleibt |
| Wand | `Wall{a,b,u,len,th}` → `Wall{start,end,direction,length,thickness}` |
| Zustand | `gBody/gDoc/gScale` → `activeBody/activeDocument/activeScale`, `curTool/toolBusy` → `currentTool/toolSwitching`, `opts` → `planOptions`, `undoLast` → `undoLastObject`, `nWalls` → `wallCount`, `lastEnd/haveLast` → `lastWallEnd/haveLastWallEnd` |
| Vorgaben | `wallMm/doorMm/winMm` → `wallThicknessMm/doorWidthMm/windowWidthMm`, `roomName` → `roomNameIndex`, `snapMm/gridMm` → `snapGridMm/visibleGridMm`, `symCat/symId/symW/symH/symRot` → `chosenCategory/chosenSymbolId/chosenWidthCm/chosenDepthCm/chosenRotation` |
| Zug/Vorschau | `p0/p1` → `dragStart/dragEnd`, `dragging` → `mouseDragging`, `ghost/nGhost/ghostOn` → `ghostLines/ghostLineCount/ghostVisible`, `hitWall/hitPos` → `openingWallIndex/openingPosition`, `symPos/symDir` → `symbolPosition/symbolDirection` |
| Konstanten | `T_…` → `TOOL_…` (`T_DIM` → `TOOL_DIMENSION`), `OP_…` → `OPTION_…`, `DK_…` → `DOOR_…`, `C_…` → `COLOR_…` (`C_WHT/C_BLK/C_SYEL` → `COLOR_WHITE/COLOR_BLACK_PLAN/COLOR_SAFETY_YELLOW`), `E_…` → `ELEMENT_…`, `CE_…` → `CELL_…`, `RA_…` → `ROOM_AREA_…`, `MAXWALL/MAXGHOST/MAXCUT` → `WALL_MAX/GHOST_LINE_MAX/CUT_LINE_MAX`, `DEF_…` → `DEFAULT_…`, `NSYM` → `CATALOG_COUNT` |
| Rechnen/Text | `AbsW` → `AbsoluteFixed`, `Hypot` → `VectorLength`, `Dot` → `DotProduct`, `Along` → `PointAlong`, `PutS/PutN/PutM/PutM2/PutField` → `AppendText/AppendNumber/AppendMeters/AppendSquareMeters/AppendListField`, `WW(…)` → `FixedAsDWord(…)`, `RND` → `RoundToPoint`, `PtFromMm/MmFromPt` → `PointsFromMm/MmFromPoints` |
| Objekte/Dokument | `GetMap/SetMap` → `ReadMapBlock/WriteMapBlock`, `DocObj` → `DocumentObject`, `SetBounds` → `ApplySheetBounds`, `rgb` → `colorRgbTable` |
| Werkzeuge/Befehle | `Status/StatusHint/Tell` → `SetStatusText/ShowToolHint/ShowMessage`, `Direction` → `DirectionAndLength`, `WallBox/AddLeaf` → `AddWallBox/AddDoorLeaf`, `ShowMove` → `ShowDragPreview`, `Finish` → `FinishDrag`, `IsOrtho/InWall` → `IsOrthogonal/PointInWall`, `ShowSymbol` → `RefreshSymbolPreview`, `CatStart` → `CategoryStart` |
| Lokale Rollen | `o/obj` → `object`, `p` → `point`/`textEnd`, `w` → `wall`/`width`, `c` → `center`, `u/v` → `direction`/`perpendicular`, `mh/bh/bi/psr/la` → `memoryHandle/bodyHandle/bodyInstance/pageSizeReport/lineAttr`, `buf/txt` → `textBuffer/labelText`, `ans/old/dir/ang/len/pos/dist` → `answer/oldScale/directionIndex/angle/length/positionAlong/signedDistance` |

### Rettungsplan-eigene Teile

| Bereich | alt → neu |
|---|---|
| Werkzeuggruppen/Rahmen | `BK_…` → `TOOLBAR_…`, `FO_…` → `FRAME_OPTION_…`, `FR_…` → `FRAME_PART_…`, `BarInfo{templ,child,nChild,feat,nFeat}` → `ToolBarInfo{templateObject,children,childCount,features,featureCount}` |
| Blattaufteilung | `Box{l,t,r,b}` → `SheetBox{left,top,right,bottom}`, `Layout{font,lead,head,draw,fire,acc,leg,over,data}` → `SheetLayout{fontSize,lineLead,headBox,drawBox,fireBox,accidentBox,legendBox,overviewBox,dataBox}` |
| Katalog | `syms/SymDef/SymEl` → `catalogPieces/CatalogPiece/PlanElement`, Felder `cat/w/h/el/sign` → `category/widthCm/depthCm/elements/signChunk`, `t/f` → `kind/fill`, `eTreppe/eSchreib/…` → `elementsStairStraight/elementsDesk/…`, `ISSIGN` → `IS_SAFETY_SIGN`, Tabellen-Makros `R/O/E/L/S/END/Z/M` → `ShapeRectangle/ShapeRounded/ShapeEllipse/ShapeLine/ShapeAcross/ShapeEnd/SignEntry/PieceEntry`, `SYM_…` → `SYMBOL_…` |
| Zeichen/Flucht | `SIGN_MM/SIGN_MIN/SIGN_GRID/SIGN_PTS/SIGN7` → `SIGN_DEFAULT_MM/SIGN_MIN_MM/SIGN_GRID_SIZE/SIGN_POINT_MAX/SIGN_7MM_PT`, `routeMm/signMm/floorKind` → `routeWidthMm/signSizeMm/floorAreaKind`, `LG_…` → `LEGEND_…`, `LB_…` → `LABEL_…`, `CR_…` → `CHECK_RESULT_…`, `FL_UNIT/FlUnit` → `FLOOR_UNIT/FloorUnits` |
| Zähler/Flächennetz | `used/nRoute/nFloor/nThinOut/nThinIn/nBad/nNote` → `usedCount/routeCount/floorCount/thinRouteOutsideCount/thinRouteInsideCount/checkBadCount/checkNoteCount`, `cutX/cutY/nCutX/nCutY` → `cutLinesX/cutLinesY/cutLineCountX/cutLineCountY`, `planLo/planHi/overLo/overHi` → `planLowCorner/planHighCorner/overviewLowCorner/overviewHighCorner` |

Umfang 1.1.1: rund 7.300 umbenannte Stellen (Engine-Globale
und -Felder, Rettungsplan-Globale und -Felder sowie lokale
Namen in den Funktionen/Methoden), keine Verhaltensänderung.
