# -*- coding: utf-8 -*-
"""
Created on Wed Feb 22 14:30:50 2023

@author: 16464
"""

import spacy 
nlp = spacy.load("en_core_web_sm")

males = ["luke", "ted", "david", "matthew", "jake", "rick","josh", "tony","aaron","michael","nick","george","john"]
girls = ["judith","tia","meg","vicky","eva","julie","rita","leah","caroline","cintihia","ariel","macy","lynn","rebecca","cinthia","mara","amy","michelle"]

pronnames = {} #stores pronouns values per name 

filename = "example.txt"
filename = "2009_03_30.txt"
# filename = "2009_05_05.txt"

turn = 0 #num of turns

output = open(filename + "output", "w")

for line in open(filename, encoding= 'utf-8'):
    name = line[:line.find('(')].strip() #gets name of message
    line = line[line.rfind(':') + 1:-1].strip() #get rid of timestamp
    
    if name not in pronnames: #add names to dictionary
        pronnames[name] = 0
        
    turn += 1 #add another turn
    print("\nTurn {}:".format(turn))
    output.write("\nTurn {}:\n".format(turn))

    print("\tSentence: {}".format(line))
    output.write("\tSentence: {}\n".format(line))
    
    doc = nlp(line) # converts to nlp
    
    for token in doc:
        word = "token: {}".format(token.text)
        speech = "pos tag: {}".format(token.pos_)
        lemma = "lemma: {}".format(token.lemma_)
        
        w_space = abs(len(word) - 25) * " "
        s_space = abs(len(speech) - 25) * " "
        
        print("\t{}{}{}{}{}".format(word, w_space, speech, s_space, lemma))
        output.write("\t{}{}{}{}{}\n".format(word, w_space, speech, s_space, lemma))
        
        if(token.pos_ == 'PRON'):
            pronnames[name] += 1
              
    
    for x in pronnames.keys():
        if x in line:
            ent = "named entities: {}".format(x)
            ent_type = "type: PERSON"
            e_space = abs(len(ent) - 25) * " "
            
            print("\t{}{}{}".format(ent,e_space,ent_type))
            output.write("\t{}{}{}\n".format(ent,e_space,ent_type))

print("\n\nMALES:")
for x in pronnames:
    if x in males:
        print("{}, {}".format(x,pronnames[x]))
        
print("\n\nFEMALES:")
for x in pronnames:
    if x in girls:
        print("{}, {}".format(x,pronnames[x]))
        
#nl = nlp(line)


# for sentence in nl.sents:
#   for token in sentence:
#     token.text, token.pos_, token.lemma_
#   for named_entity in sentence.ents:
#     named_entity.text, named_entity.label__