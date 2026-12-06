"""
Bullets gen
---

Generates the bullets.

You paste a phar or whatever.
And it outputs a bullet of those.

eg:

"The mitochondria is the powerhouse of the cell, it is involved
in cellular respiration the process of generating ATP, ATP is
the molecules cells use to store energy."

May output:

mitochondria - powerhouse of the cell
cellular respiration - the process of generating ATP
ATP - is the molecules cell use to store energy.
"""
import re


nouns = []
with open("core/noun.txt", "r", encoding="utf-8") as f:
    for line in f:
        nouns.append(line.strip())
    f.close()
def get_nouns(input_phar):
    """
    :param input_phar: The input phar or whatever.
    :return: Outputs all the nouns found
    """
    nouns_found = []
    for word in input_phar.lower().split():
        word = re.sub(r"^[^\w]+|[^\w]+$", "", word)
        if word in nouns:
            nouns_found.append(word)
    return nouns_found

def get_meaning(input_phar,nouns_found_custom=None):
    """
    :param input_phar: The input phar or whatever.
    :param nouns_found_custom: You can either let this func run get_nouns or paste the list of nouns yourself, this is useful if the user wants to define the nouns themselves
    :return: Pairs of nouns and their meaning
    """
    if nouns_found_custom is None:
        nouns_found = get_nouns(input_phar)
    else:
        nouns_found = nouns_found_custom
    meaning = []
    sentences = re.split(r"[,!?]", input_phar)
    for current_sentence in sentences:
        for i, word in enumerate(current_sentence.lower().split()):
            word = re.sub(r"[^\w]", "", word)
            if word in [n.lower() for n in nouns_found]: # Check if the word next to it, itself is a noun, if then they're likely pairs
                words = current_sentence.lower().split()
                if i + 1 < len(words):
                    next_word = re.sub(r"[^\w]", "", words[i + 1])
                    if next_word in [n.lower() for n in nouns_found]:
                        word += " " + next_word
                meaning.append((word, current_sentence.strip()))
                break # Stop here so that the other nouns in the same sentence is ignored
    return meaning
def generate_bullets(meanings_pair,divider=":",starter="- "):
    """
    :param meanings_pair: The output of get_meaning
    :param divider: String used to divide the noun and meaning
    :param starter: The start of the bullet
    :return: Returns the bullet  string
    """
    final_output = ""
    for pair in meanings_pair:
        final_output += f"{starter}{re.sub(r"[^\w\s]", "", pair[0])} {divider} {re.sub(r"[^\w\s]", "", pair[1].lower())}\n"
    return  final_output