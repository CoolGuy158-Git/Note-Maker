"""
Completeness evaluation
---

This attempts to verify a sentence's completeness via a conditionals.
"""

transition_words = []
with open("core/transition_words.txt") as f:
    for line in f:
        transition_words.append(line.strip())
aux_verb = []
with open("core/aux_verb.txt") as f:
    for line in f:
        aux_verb.append(line.strip())
trailing_words = []
with open("core/trailing_words.txt") as f:
    for line in f:
        trailing_words.append(line.strip())
trailing_words = tuple(trailing_words)
aux_verb = tuple(aux_verb)
transition_words = tuple(transition_words)
def eval_com(sentence:str):
    sentence = sentence.lower().replace('.','').replace('?','').replace('!','').replace(',', '') # Normalize the sentence to prevent false positives and negatives
    score = 0 # The  higher the score, the more likely it is complete
    if len(sentence.split()) <= 1: # If it's one or below, it is 100% incomplete
        score -= 1000000
    # Tbf, I could've simplified these three to one if, but ehh
    if len(sentence.split()) > 3: # Yea being less than 3 sentence is a pretty big sign to back off, but do you ever just tell yourself "there's still a chance"... Perhaps even I do too
        score += 10
    else:
        score -= 10
    if not sentence.endswith(trailing_words): # Also if trailing words yea
        score += 10
    else:
        score -= 10
    if not sentence.endswith(aux_verb): # If it ends with an auxiliary verb, it's likely to be incomplete
        score += 10
    else:
        score -= 10
    if not sentence.endswith(transition_words): # If it ends with a transition word it's likely to be incomplete
        score += 5
    else:
        score -= 5
    if len(sentence.split()) > 5: # If sentence is less than five, there's a high likelihood its incomplete
        score += 3
    else:
        score -= 3

    # Now calculate the score percentage
    # Assuming you didn't change the algo
    # The max score is 38
    max_score = 38
    score_percentile = (score/max_score)*100
    print(f"Sentence: {sentence}, score: {score}, score_percentile: {score_percentile}")
    return score_percentile
