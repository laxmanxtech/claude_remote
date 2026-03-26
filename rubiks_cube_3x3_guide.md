# 3x3 Rubik's Cube - Complete Guide to Solving

---

## UNDERSTANDING THE CUBE

### Face Names & Colors (Standard)

```
         [TOP / UP]
           WHITE
              |
[LEFT]  [FRONT] [RIGHT] [BACK]
ORANGE  GREEN   RED     BLUE
              |
         [BOTTOM / DOWN]
           YELLOW
```

### Face Abbreviations

```
  U = Up     (White)
  D = Down   (Yellow)
  F = Front  (Green)
  B = Back   (Blue)
  L = Left   (Orange)
  R = Right  (Red)
```

### How the Cube Looks (Unfolded / Net View)

```
            +-------+
            | W W W |
            | W W W |   <-- TOP (White)
            | W W W |
  +---------+---------+---------+---------+
  | O O O | G G G | R R R | B B B |
  | O O O | G G G | R R R | B B B |   <-- Middle Band
  | O O O | G G G | R R R | B B B |
  +---------+---------+---------+---------+
            | Y Y Y |
            | Y Y Y |   <-- BOTTOM (Yellow)
            | Y Y Y |
            +-------+
```

### Move Notation

```
  Clockwise Turn      = Letter alone   (e.g. R)
  Counter-Clockwise   = Letter + '     (e.g. R')
  Double Turn (180°)  = Letter + 2     (e.g. R2)
```

---

## STEP 1 — WHITE CROSS

**Goal:** Make a cross on the top (white) face, with edge colors matching the center of each side.

```
  TARGET LOOK (Top View):

      +-------+
      | . W . |
      | W W W |
      | . W . |
      +-------+

  Side view check — edges must match:

      [GREEN]   [RED]    [BLUE]   [ORANGE]
       . G .    . R .    . B .    . O .
       G G G    R R R    B B B    O O O
       . . .    . . .    . . .    . . .
```

### How to Place White Edges

1. Find a white edge piece (e.g. White-Green edge).
2. Bring it to the top layer aligned over its color center.
3. If the white edge is in the bottom layer:

```
  White edge on bottom, white facing DOWN:

       F2   (spin front face twice)

  White edge on bottom, white facing SIDE:

       F  U  R  U'  R'  F'
```

**Tip:** Do NOT worry about corners yet — just the 4 edge pieces.

---

## STEP 2 — WHITE CORNERS (Complete White Face)

**Goal:** Fill in the 4 white corners so the entire top face is white AND each corner's side colors match.

```
  TARGET (Top View):

      +-------+
      | W W W |
      | W W W |
      | W W W |
      +-------+

  Side view:

      G G G   R R R   B B B   O O O
      G G G   R R R   B B B   O O O
      . . .   . . .   . . .   . . .
```

### Corner Insertion Algorithm

Find the white corner in the bottom layer. Position it below where it needs to go, then repeat until solved:

```
  Algorithm (repeat up to 5x):

      R  U  R'  U'

  Visual:

   Before:          After R U R' U':

   W  .  .          .  .  .
   .  G  .          .  G  W
   .  .  .          .  .  .
```

**Tip:** If the white corner is stuck in the top, do `R U R'` once to bring it to the bottom, then solve normally.

---

## STEP 3 — MIDDLE LAYER EDGES

**Goal:** Place the 4 middle-layer edges (no yellow on them).

```
  TARGET (Front View):

      W W W
      G G G   <-- top two rows done
      G G G
      . . .
```

### Two Algorithms

**Insert edge to the RIGHT:**
```
  U  R  U'  R'  U'  F'  U  F
```

**Insert edge to the LEFT:**
```
  U'  L'  U  L  U  F  U'  F'
```

### How to Use Them

1. Find a middle-layer edge piece in the top (U) layer — it will have NO yellow.
2. Rotate U until the edge's front color matches the front center.
3. Check which direction the edge needs to go (left or right), and apply the algorithm.

```
  Edge needs to go RIGHT:         Edge needs to go LEFT:

      +-------+                       +-------+
      | . G . |                       | . R . |
      | . U . |                       | . U . |
      +-------+                       +-------+

     Use: U R U' R' U' F' U F     Use: U' L' U L U F U' F'
```

---

## STEP 4 — YELLOW CROSS

**Goal:** Make a cross on the bottom (yellow) face. The sides don't need to match yet.

```
  START states you might see (bottom face, looking UP):

  Dot:         L-Shape:      Line:        Cross (done!):

  . . .        . . .         . . .        . Y .
  . Y .        . Y Y         Y Y Y        Y Y Y
  . . .        . Y .         . . .        . Y .
```

### Algorithm (run 1, 2, or 3 times):

```
  F  R  U  R'  U'  F'

  Dot    → run 3x
  L-Shape → run 2x (orient L so it points top-left corner: ┘ shape)
  Line   → run 1x  (orient line horizontal)
  Cross  → skip!
```

---

## STEP 5 — ORIENT YELLOW CROSS (Sune / Anti-Sune)

**Goal:** Rotate the yellow cross edges so each side color matches its center.

```
  Example: Yellow cross edges don't match sides yet

      . Y .          . Y .
      G Y .   →     G Y G    (all 4 sides match)
      . Y .          . Y .
```

### Algorithm — AUF (rotate U until 2 edges match, then):

```
  R  U  R'  U  R  U2  R'
```

Run once or twice until all 4 cross edges match their centers.

---

## STEP 6 — POSITION YELLOW CORNERS

**Goal:** Get the 4 yellow corners into the right positions (they can be twisted wrong — that's okay for now).

```
  Find a corner already in its correct position (check colors match).
  Hold that corner at Front-Right-Top.
  Apply:

      U  R  U'  L'  U  R'  U'  L

  Repeat until all 4 corners are in the right position.
```

---

## STEP 7 — ORIENT YELLOW CORNERS (Final Step!)

**Goal:** Twist the yellow corners so yellow faces up. This solves the cube!

```
  Hold the cube with an UNSOLVED corner at Front-Right-Bottom.

  Algorithm:

      R'  D'  R  D

  Repeat this 2 or 4 times until that corner's yellow is on top.
  Then rotate ONLY the bottom layer (D) to bring the next
  unsolved corner to Front-Right-Bottom. Repeat.

  !! IMPORTANT: Do NOT rotate the whole cube between corners. !!
  Only turn the D (bottom) layer.
```

```
  Visual flow:

  Corner twisted:    After R'D'RD x2:    After R'D'RD x4:

    . . Y              . . .               Y . .
    . . .    →         . . .    →          . . .
    . . .              . . Y               . . .
```

When the last corner is solved, a final D (or D' or D2) rotation locks the bottom layer into place.

---

## FULL ALGORITHM CHEAT SHEET

```
  STEP 1  White Cross       F U R U' R' F'  (edge flip)
  STEP 2  White Corners     R U R' U'       (repeat up to 5x)
  STEP 3  Middle Right      U R U' R' U' F' U F
  STEP 3  Middle Left       U' L' U L U F U' F'
  STEP 4  Yellow Cross      F R U R' U' F'  (repeat 1-3x)
  STEP 5  Align Cross       R U R' U R U2 R'
  STEP 6  Corner Position   U R U' L' U R' U' L
  STEP 7  Corner Orient     R' D' R D       (repeat 2 or 4x per corner)
```

---

## COLOR PATTERN REFERENCE

```
  STANDARD COLOR OPPOSITES:

    White  ↔  Yellow
    Green  ↔  Blue
    Red    ↔  Orange

  PIECE TYPES:

    Centers (6)  — 1 color  — never move relative to each other
    Edges  (12)  — 2 colors — between two faces
    Corners (8)  — 3 colors — at intersection of three faces

  TOTAL PIECES:  6 + 12 + 8 = 26 visible pieces (+ 1 hidden core)
```

---

## TIPS & TRICKS

- Always solve White on TOP first (easier to track).
- Centers are fixed — they tell you what color each face is.
- If the cube gets messed up mid-solve, undo your last moves (in reverse).
- Practice Steps 1-2 without algorithms — intuition is faster.
- Average beginner solve: ~2 minutes. With practice: under 1 minute.

---

## PRACTICE PLAN

```
  Week 1:   Learn Steps 1-2 (White face) from memory
  Week 2:   Add Steps 3-4 (Middle + Yellow cross)
  Week 3:   Complete all 7 steps without peeking
  Week 4:   Speed up — aim for under 3 minutes
  Month 2+: Learn CFOP method for advanced solving
```

---

*Good luck, and enjoy the solve!*
