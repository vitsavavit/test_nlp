import logging
import os.path
import sys


if __name__ == '__main__':
    program = os.path.basename(sys.argv[0])
    logger = logging.getLogger(program)

    logging.basicConfig(format='%(asctime)s: %(levelname)s: %(message)s')
    logging.root.setLevel(level=logging.INFO)
    logger.info("running %s" % ' '.join(sys.argv))

    prevocab_thai = open("data/train/datasets/AllOut", "r").read().split("|")
    prevocab_thai.insert(0, "<PAD>")
    prevocab_thai.insert(1, "<UNK>")

    vocab_thai = prevocab_thai
    i=0
    while(i < len(vocab_thai)):

        if(vocab_thai[i] == ' ' or vocab_thai[i] == ':' or vocab_thai[i] == '\n' or vocab_thai[i] == '"'
          or vocab_thai[i] == '[' or vocab_thai[i] == ']' or vocab_thai[i] == '(' or vocab_thai[i] == ')'
           or vocab_thai[i] == ',' or vocab_thai[i] == '.' or vocab_thai[i] == '/' or vocab_thai[i] == '\\'
          or vocab_thai[i] == '' or vocab_thai[i] == ':' or vocab_thai[i] == ':'):
            vocab_thai.pop(i)
        i+=1

    data_dir = "data/"
    print(vocab_thai)

    with open('ThaiVocab', 'w') as outfile:
        i=0
        while(i < len(vocab_thai)):
            if(i == len(vocab_thai)-1):
                outfile.write(vocab_thai[i])
            else:
                outfile.write(vocab_thai[i]+" ")
            i+=1
