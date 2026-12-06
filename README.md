# Crochet Pattern Maker

## Demo
Demo Video: <https://youtu.be/X5JVHgUKS3U>

## GitHub Repository
GitHub Repo: <https://github.com/Carolina-Ingram/ANGM2305-final-project-Carolina-Ingram.git>

## Description
### What My Project Is:
My "Crochet Pattern Maker" program is a simple drawing program where users can add, move, and rotate crochet symbols on a drawing page and export the page as a png file to create their own custom crochet pattern.

### How My Project Works:
There’s a bar at the top of the program with 15 buttons, 14 stitch buttons and 1 export button. When clicked with the mouse, each stitch button (Ch, Sc, Sc Inc, Sc Dec, Hdc, Hdc Inc, Hdc Dec, Dc, Dc Inc, Dc Dec, Tc, Tc Inc, Tc Dec, and Sl St) draws the appropriate stitch symbol (chain, single crochet, single crochet increase, single crochet decrease, half double crochet, half double crochet increase, half double crochet decrease, treble crochet, treble crochet increase, treble crochet decrease, and slip stitch) on the page like a text program. 20 symbols are drawn in a row starting at the top left corner and ending at the top right corner. The rest of the rows are drawn the same way below their preceding row. Once the whole page is filled, the process restarts. 

The user can click a symbol with the mouse to select it. A green box will appear around all selected symbols to indicate that they’re selected and an instructions box will appear at the bottom of the page with instructions on how the symbols can be edited. To deselect a symbol, the user can either click the symbol again or click a blank area on the page. The user can move a single or group of selected symbols using their keyboard arrow keys, tapping them to move the symbol(s) 5 pixels at a time or holding them to move the symbol(s) quicker. If the user tries to move the symbols off the page, an error message will appear telling them why they can’t move the symbol further. The user can rotate a single selected symbol by tapping or holding the comma or period keys. The period key rotates the symbol 22.5° clockwise while the comma key rotates the symbol 22.5° counter clockwise. If the user attempts to rotate multiple symbols at once, an error message will appear telling them that they can only rotate one symbol at a time. The user can also delete symbols by selecting them and tapping or holding the backspace button.

Once the user is done with their pattern, they can click the export button in the top right corner of the program to export the page as a png. If the user tries to export with symbols selected, an error message will appear telling them to deselect the symbols first. The png files are saved in the pattern_exports folder inside the src folder and named “pattern_###.” In order to prevent existing png files from being written over, the program searches for existing png files inside the pattern_exports folder until it reaches a filename that does not already exist. If pattern_001.png through pattern_999.png already exist inside the patterns_exports folder, an error message will appear telling the user that too many files exist to export the pattern. If and when the pattern is exported, a confirmation message will appear with the option to either continue editing or end the program. The program can also be ended by pressing the escape key.

### Design Considerations:
I decided to keep the program’s design simple to make ample room for the page. I added colors to the symbol highlight function and message prompts to clearly highlight which symbols the user can edit, how the user can edit them, and where user engagement is needed. I also added message prompts and instructions to help the user understand how to use the program.

### Future Areas of Improvement:
I would like to add a color change function where users can change the color of selected symbols, so users can color code their rows. I added just the basic stitches, so adding more stitches could make the program more useful. Because the user is expected to populate and arrange a couple symbols at a time, I would also like to update the symbol drawing feature to detect when the user has arranged the symbols. That way, when the user populates more symbols, they're drawn in the top left corner instead of continuing from where the last symbol was drawn. The user’s experience would also likely be better if the symbols could be moved and rotated using the mouse as well. It would also be useful to expand the grouping feature to allow the user to rotate and delete more than one symbol at a time. Finally, it would be helpful to allow the user to choose their own file name, so they don’t have to change it after exporting if they don’t like the default name.

## Research and References
### Pygame Documentation
I referenced the [color](https://pyga.me/docs/ref/color.html), [display](https://pyga.me/docs/ref/display.html), [draw](https://pyga.me/docs/ref/draw.html), [event](https://pyga.me/docs/ref/event.html), [font](https://pyga.me/docs/ref/font.html), [image](https://pyga.me/docs/ref/image.html), [key](https://pyga.me/docs/ref/key.html), [mouse](https://pyga.me/docs/ref/mouse.html), [rect](https://pyga.me/docs/ref/rect.html), [surface](https://pyga.me/docs/ref/surface.html), and [transform](https://pyga.me/docs/ref/transform.html) pages for basically everything and found some of the github references through the example links on these pages.

### Fixing Windows Fullscreen Issue
I referenced the [Issue 2380 GitHub page](https://github.com/pygame-community/pygame-ce/issues/1221) to: 
- store device screen dimensions
- toggle between minimized window and fullscreen before deciding to remove this feature

### Crochet Symbols
I referenced [crochetkim.com](https://crochetkim.com/crochet-symbols-charts/) to create drawing instructions for ch, sc, hdc, dc, and tr symbols and [crochetpedia.com](https://crochetpedia.com/crochet-chart-symbols/) to create drawing instructions for inc, dec, and sl st symbols.

### Adding a Border to a Rectangle
I referenced [ui.py by FreqShow on GitHub](https://github.com/adafruit/FreqShow/blob/53c517eba98ab11b2d119d9e5b366aba9630e432/ui.py#L103) to create a filled rectangle with a border. 

### Using Fonts
I referenced [bmo.py by tyler314 on GitHub](https://github.com/tyler314/BMO/blob/3a2c0b83765f8371ef8d9bcd46f1ca17685cf213/bmo.py#L28) to:
- store fonts
- render fonts
- store width and height of text
- blit text to the middle of the button.

### Tracking Mouse Activity
I referenced [geeksforgeeks.org](https://www.geeksforgeeks.org/python/how-to-create-a-text-input-box-with-pygame/) to:
- detect when and where the mouse is pressed 
- identify when a button is pressed and draw the appropriate symbol

I referenced [coderivers.org](https://coderivers.org/blog/pygame-gui-selection-list-python/) to:
- detect when the mouse presses a symbol
- add and remove symbols from selected list

### Rotating Symbol
I referenced the [How do I make an object in pygame rotate](https://stackoverflow.com/questions/67353690/how-do-i-make-an-object-in-pygame-rotate) and [How do I rotate an image aorund its center using Pygame?](https://stackoverflow.com/questions/4183208/how-do-i-rotate-an-image-around-its-center-using-pygame/54714144#54714144) pages on stackoverflow.com to attempt to:
- rotate symbols
- get the center of the symbol
- use the center of the symbol to rotate symbols in place

I referenced [aswinkumarks' contributions to tank.py on GitHub](https://github.com/aswinkumarks/tank-war/blob/d4096cf46c2f51f21d6c2a7121b5db8fa3fd3675/tank.py#L210) to set rotated surface as self.surface to get rotations to work.

### Holding Keys
I referenced the [Can I have different pygame.set_repeat() values for different keys?](https://stackoverflow.com/questions/61737501/can-i-have-different-pygame-set-repeat-values-for-different-keys) page on stackoverflow.com to create a cooldown for the keys that I don't want repeating as fast as the move keys do.

### Exporting Pattern
I referenced [root.py by Podshot on GitHub](https://github.com/Podshot/MCEdit-Unified/blob/90abfb170c65b877ac67193e717fa3a3ded635dd/albow/root.py#L150) and [app.py by surya-veer on GitHub](https://github.com/surya-veer/RealTime-DigitRecognition/blob/a38bb7b23b6c02d7948bebdb506fd0fffea05f57/app.py#L84) to save the page as a png file.

I referenced the [python documentation](https://docs.python.org/3/library/os.path.html#module-os.path) to check if exported patterns already exist using os.path.exists.

### Symbol Highlight, Edit Instructions, Error Message, and Export Confirmation
I referenced the [shades of green](https://www.artcraftblend.com/blogs/colors/shades-of-green) and [shades of red](https://www.artcraftblend.com/blogs/colors/shades-of-red) pages on artcraftblend.com to get the rgb values for the green and red used on the symbol highlight box, edit instructions box, error message okay buttons, export continue button, and export shutdown button.