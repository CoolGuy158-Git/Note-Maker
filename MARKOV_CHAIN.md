# Markov Chain

<small>Experimental</small>

---

## What is a Markov Chain

---

<small>Skip to: [Markov Chain Usage](#markov-chain-usage), if you already know what it is.</small>

A Markov chain is a ["stochastic process describing a sequence of possible events in which the probability of each event depends 
only on the state attained in the previous event"](https://en.wikipedia.org/wiki/Markov_chain).

This means that a Markov chain, essentially *trains* by making relationships with words(or any event really) and it's possible 
outcomes.

It predicts the next event (In this case words), by looking at past events.

There are **probabilities** tied to certain outcomes.

For example:

Given the word: ```He```

And 3 sentences: 
```He sat on a car```,
```He ate the cake```,
```He sat on a couch```

The word ```sat``` will more likely come after ```he``` with a ratio of ```2/1```

### Is it AI?

---

Markov chains are **not** primarily considered as Artificial Intelligence. 

AI is defined as ["the capability of computational systems to perform tasks typically associated with human intelligence, such as learning, reasoning, problem-solving, perception, and decision-making"](https://en.wikipedia.org/wiki/Artificial_intelligence).

Markov chains do not *usually* exhibit these kinds of behaviors as they are quite literally a list of **possible** future outcomes given an event.

It also can not generalize, meaning anything it has not encountered before, it can not predict the future outcome.

---

---

## Markov Chain Usage

---

In this project, the [Markov Chain](extra_scripts/markov.py) is primarily used to *attempt* to add extra words to incomplete definitions.

Do note that these additions *most of the time* are nonsensical as it can not learn actual definitions and relies on knowing what comes after.

However, it may produce somewhat locally coherent phrases.

### Data

Your data is **safe**.

We merely create a temporary file containing words and probabilities both from our given set_knowledge.nm, and transition_words.txt.

We also use your pasted text in order to add more words for it to actually be subject and topic oriented.

However after the markov runs, the temp file is immediately deleted.

We also send **none** of the data online, all of this happens **locally**.

---

### Disable

By default, the markov chain is disabled.

However, you can enable/disable it by clicking the ```Markov``` button.

You can also disable this button from appearing by toggling ```markov_button```
in [settings](core/settings.nm) to False.
