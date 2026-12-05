# Crochet Pattern Maker

## Demo
Demo Video: <URL>

## GitHub Repository
GitHub Repo: <https://github.com/Carolina-Ingram/ANGM2305-final-project-Carolina-Ingram.git>

## Description
Description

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