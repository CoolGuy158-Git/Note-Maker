# Note Maker
<small>Yet Another Note Maker App</small>

![NoteMaker Image](assets/pictures/Banner.png)
---

## For the casual users

### What is Note Maker

Very generic name I know,

But note maker is <strong>FAR</strong> from generic!

It employs a <strong>state of the art</strong> heuristic technology,
this means, <strong>no AI</strong> was implemented in the making of your notes,
no giant <strong>LLM feeding</strong> off your teacher's .txt, just python, 
and a bunch of conditionals.

### Why you should try it

Are you a privacy conscious student?

Do you wonder what those big tech are doing to the notes I sent them?

If so you're in luck! As I have said a billion times, 
<strong>Note Maker uses NO AI!!!</strong>

Simply paste in your notes, and it <strong>outputs bullets</strong>...
Bullets as in like the notes bullets ifykyk,
And even categorizes it into subjects, using state of the art
<strong>800+ LINES PYTHON LIST!!!</strong>

So what are you waiting for?

Don't fail miserably,

Fail fashionably with Note Maker, <strong>TODAY!</strong>

### Donate

Buy me a [coffee](https://ko-fi.com/coolguy158) to fuel my study sesh! 

---

## For developers

### What

Note Maker is heuristic based Note tool,

It finds nouns (via a huge list of nouns see: core/noun.txt)

And finds which sentence it belongs in and uses that as the explanation.

It also identifies key-words (see: core/subject_class.nm)

And uses that as the title.

### Example

```txt
"The mitochondria is the powerhouse of the cell, it is involved
in cellular respiration the process of generating ATP, ATP is
the molecules cells use to store energy."

Expected output:

biology

-mitochondria : the mitochondria is the powerhouse of the cell
-cellular respiration : it is involved in cellular respiration the process of generating atp
-atp : atp is the molecules cells use to store energy
```

(Note: This is assuming you kept all the default formatting settings, see: core/settings.nm)

### Contributions

Contributions are <strong>HIGHLY</strong> appreciated.

Bug reports, PR, anything is great!

What you can contribute:

- [ ] Improve the GUI
- [ ] Add more nouns
- [ ] Add more subject class
- [ ] Fix bugs
- [ ] Add more themes

### Credits

---

<p><strong>Creator: </strong><a href="https://github.com/CoolGuy158-Git">CoolGuy158</a></p>
<p><strong>Buy me a coffee so I can study: </strong><a href="https://ko-fi.com/coolguy158">Kofi</a></p>
<p><strong>Share it to others: </strong><a href="https://coolguy158.itch.io/note-maker">Itch</a></p>
<p><strong>Themes: </strong><a href="https://github.com/a13xe/CTkThemesPack">CTkThemesPack</a></p>

### Notes

---

- Click enter twice to submit your pasted thing
- The terminal may appear during run, don't be afraid of it, it's just being transparent.
- To change appearance and other options, go to ```core/settings.nm```
- When making notes for text that aren't in the field of science or math, toggle False "remove_nonspecific" in settings.
