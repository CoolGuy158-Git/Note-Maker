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
from extra_scripts.word_importance import judge
from notes_gen.subject_class import pick_subject, subjects
from extra_scripts.completeness_eval import eval_com
from extra_scripts.markov import train, markov_model_add, delete_temp

nouns = []
with open("core/noun.txt", "r", encoding="utf-8") as f:
    for line in f:
        nouns.append(line.strip())
    f.close()
def get_nouns(input_phar, discard_percentage=0.40, remove_nonspecific = True, use_markov=True):
    """
    :param input_phar: The input phar or whatever.
    :param discard_percentage: The percentage of nouns to discard.
    :param remove_nonspecific: Remove the non-specific nouns, toggle True or False.
    :return: Outputs N% of all the most common nouns found
    """
    if use_markov:
        train(input_phar)
    nouns_found = []
    nouns_found_freq = {} # Keep a frequency of how many times that noun has been spotted, struct - noun : int
    for word in input_phar.lower().split():
        word = re.sub(r"^[^\w-]+|[^\w-]+$", "", word)
        if word in nouns:
            keep = True
            if remove_nonspecific:
                score_percentage_keep = 50
                score, score_percentage = judge(word)
                keep = False
                if score_percentage >= score_percentage_keep:
                    keep = True
            if not nouns_found_freq.get(word) and keep: # if noun is already seen don't append it anymore
                # Note: This method assumes the first instance of the noun is always the MAIN meaning of it.
                # Algorithm maybe further improved
                nouns_found.append(word)
            nouns_found_freq[word] = nouns_found_freq.get(word, 0) + 1
    # Add more score to words which is found in the respected subject category
    # This is based on the subject that pick subject says
    subject = pick_subject(input_phar)
    relevant_words = subjects.get(subject, [])
    for word in relevant_words:
        for noun in nouns_found:
            if noun.lower() == word.lower():
                nouns_found_freq[noun] = nouns_found_freq.get(noun, 0) + 3 # Add 3 points for relevance
    if not len(nouns_found) < 16: # If nouns found is 1-15 then yea, just don't remove any
        for i in range(int(len(nouns_found) * discard_percentage)): # Now remove N% of least seen nouns, in this case 40%
            # This attempts to only show most relevant nouns via frequency distribution
            # Change the number if you want higher or lower tolerance
            least_seen = min(nouns_found, key=lambda noun: nouns_found_freq[noun])
            nouns_found.remove(least_seen)
    return nouns_found

def get_meaning(input_phar,nouns_found_custom=None, discard_percentage=0.40, remove_nonspecific = True, use_markov=True):
    """
    :param input_phar: The input phar or whatever.
    :param discard_percentage: The percentage of nouns to discard.
    :param remove_nonspecific: Remove the non-specific nouns, toggle True or False.
    :param nouns_found_custom: You can either let this func run get_nouns or paste the list of nouns yourself, this is useful if the user wants to define the nouns themselves
    :return: Pairs of nouns and their meaning
    """
    if nouns_found_custom is None:
        nouns_found = get_nouns(input_phar, discard_percentage=discard_percentage, remove_nonspecific=remove_nonspecific, use_markov=use_markov)
    else:
        nouns_found = nouns_found_custom
    meaning = []
    sentences = re.split(r"(?<=[.!?])\s+", input_phar) # So split sentence like this but, if sentence is like split because of ",", still append next sentence as part of its meaning.
    meanings_found = []
    for current_sentence in sentences:
        fragments = current_sentence.split(",")
        for fragment in fragments:
            for i, word in enumerate(fragment.lower().split()):
                word = re.sub(r"[^\w-]", "", word)
                if word in [n.lower() for n in nouns_found]: # Check if the word next to it, itself is a noun, if then they're likely pairs
                    words = fragment.lower().split()
                    if i + 1 < len(words):
                        next_word = re.sub(r"[^\w-]", "", words[i + 1])
                        if next_word in [n.lower() for n in nouns_found]:
                            word += " " + next_word
                    if word not in meanings_found:
                        meaning.append((word, fragment.strip(), current_sentence))
                        meanings_found.append(word)
                    break # Stop here so that the other nouns in the same fragment is ignored
    if use_markov:
        for i, pair in enumerate(meaning):
            if eval_com(pair[1]) <= 90:
                completed = markov_model_add(pair[1])
                meaning[i] = (pair[0], completed, pair[2])
        delete_temp()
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
        final_output += f"{starter}{re.sub(r'[^\w\s-]', '', pair[0])} {divider} {re.sub(r"[^\w\s\-|<>]", '', pair[1].lower())}\n"
    return  final_output