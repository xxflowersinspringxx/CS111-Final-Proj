# Adding Sound to Your Turtle Program

1. **upload sound files to your program files** 

You have to find your own audio files and upload them to the file tree.
(.wav is best for short effects, .mp3 for music. Other formats may work, but you'll just have to try them)

2. Turn on the **audio toggle** in zyBooks so sound can play.

3. **CODE - Use turtle_sound library**.  

Here is an example:

```python
import turtle
import turtle_sound            # adds sound commands to the screen

s = turtle.Screen()

# Register each sound once before using it (like images for turtle shapes)
s.register_sound("music.mp3")
s.register_sound("beep.wav")

s.loop_sound("music.mp3")      # play over and over
s.play_sound("beep.wav")       # play once
s.stop_sound("music.mp3")      # stop one sound
s.stop_all_sounds()            # stop everything
```

File names must match your uploaded files exactly, including capitals and the extension.