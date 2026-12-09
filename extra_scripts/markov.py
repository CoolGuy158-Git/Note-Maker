"""
Markov Chain

---

This attempts to complete your given sentence.
It isn't pretrained, and trains strictly on current data you give it (And set_knowledge and transition_words, in order to know common words and transitions).
It immediately forgets it after it has been used.
It works best on bigger inputs.
"""
import os
import random
import ast
import extra_scripts.completeness_eval as completeness_eval

model_temp = "temp/markov_temp.txt"

def train(raw_input):
    additional_knowledge = ""
    with open("core/set_knowledge.nm", "r", encoding="utf-8") as f: # This is lets it know additional words, common things, and stuff
        for line in f:
            if not line.startswith("# "):
                additional_knowledge += line
    with open("core/transition_words.txt", "r", encoding="utf-8") as f: # This lets it just know common transitional words and phrases
        additional_knowledge += " "
        for line in f:
            if not line.startswith("# "):
                additional_knowledge += line
    raw_input += f"\n\n\n{additional_knowledge}" + f"\n\n\n{raw_input}" # Why raw input twice? So that there's more instance of it, thus the rng will favor it, inefficient ik
    words = raw_input.split()
    model = {} # Model shall look like: {word:[word,word,word],}
    for i, word in enumerate(words[:-1]):
        next_word = words[i + 1]
        model.setdefault(word, []).append(next_word)
    with open(model_temp, "w", encoding="utf-8") as f:
        f.write(str(model))
    return model

def markov_model_add(sentence):
    """
    Finally
    The Markov chain will attempt to add words,
    to any sentence deemed unimportant.
    It will continuously ask the completeness_evaluate to evaluate.
    Only after passing 90% will it consider its job done.
    """
    with open(model_temp, "r", encoding="utf-8") as f:
        model = ast.literal_eval(f.read())
    output = sentence + " | " # This shall separate what the markov outputs from the og text
    words = output.split()
    for word in words:
        if not completeness_eval.eval_com(output.replace("|", "").strip()) > 90:
            if word in model:
                output += " " + random.choice(model[word])
                print(f"Adding word: {word} to output: {output}")
            else:
                # output += random.choice(model[random.choice(list(model.keys()))]) I originally thought of doing this, then realized it'll make incoherent shit sooo
                output += " <<NO POSSIBLE TRANSITIONS FOUND>>"
                break
        else:
            break
    return output
def delete_temp():
    try:
        if os.path.exists(model_temp):
            os.remove(model_temp)
        return "DONE"
    except Exception as e:
        return e