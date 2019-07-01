{\rtf1\ansi\ansicpg1252\cocoartf1671\cocoasubrtf500
{\fonttbl\f0\fnil\fcharset0 Tahoma;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww10800\viewh8400\viewkind0
\pard\tx566\tx1133\tx1700\tx2267\tx2834\tx3401\tx3968\tx4535\tx5102\tx5669\tx6236\tx6803\pardirnatural\partightenfactor0

\f0\fs24 \cf0 Word Embedding : Word2Vec\
\
Preprocess:\
	- \uc0\u3648 \u3605 \u3619 \u3637 \u3618 \u3617  data \u3592 \u3634 \u3585  code gen_words.py \u3592 \u3632 \u3652 \u3604 \u3657  \u3652 \u3615 \u3621 \u3660 \u3605 \u3634 \u3617  /data/train/datasets\
	\uc0\u3650 \u3604 \u3618 \u3619 \u3623 \u3617 \u3649 \u3621 \u3657 \u3623 \u3592 \u3632 \u3652 \u3604 \u3657  AllOut\
	- \uc0\u3605 \u3656 \u3629 \u3617 \u3634 \u3649 \u3618 \u3585  word \u3649 \u3605 \u3656 \u3621 \u3632 \u3588 \u3635 \u3650 \u3604 \u3618 \u3585 \u3634 \u3619 \u3651 \u3594 \u3657  deepcut \u3627 \u3619 \u3639 \u3629  tokenize \u3592 \u3634 \u3585  pythainlp \u3629 \u3656 \u3634 \u3609  document \u3652 \u3604 \u3657 \u3607 \u3637 \u3656 \
	https://pythainlp.readthedocs.io/en/latest/pythainlp-1-4-thai/\
	- \uc0\u3650 \u3604 \u3618 \u3651 \u3609 \u3607 \u3637 \u3656 \u3609 \u3637 \u3657 \u3649 \u3618 \u3585 \u3605 \u3634 \u3617  code \u3651 \u3609 \u3652 \u3615 \u3621 \u3660  predata.py\
** \uc0\u3648 \u3617 \u3639 \u3656 \u3629 \u3649 \u3618 \u3585 \u3629 \u3629 \u3585 \u3617 \u3634 \u3605 \u3634 \u3617  data \u3607 \u3637 \u3656 \u3648 \u3605 \u3619 \u3637 \u3618 \u3617 \u3652 \u3623 \u3657 \u3649 \u3621 \u3657 \u3623 \u3592 \u3632 \u3652 \u3604 \u3657 \u3604 \u3633 \u3591 \u3652 \u3615 \u3621 \u3660  ThaiVocab\
\
Train word2vec\
	- run \uc0\u3652 \u3615 \u3621 \u3660  train_word2vec_model \u3605 \u3656 \u3629 \u3604 \u3657 \u3623 \u3618  \u3594 \u3639 \u3656 \u3629  data \u3614 \u3619 \u3657 \u3629 \u3617 \u3585 \u3633 \u3610 \u3594 \u3639 \u3656 \u3629  output \u3586 \u3629 \u3591  model \u3649 \u3621 \u3632 \u3605 \u3633 \u3623  vector\
\uc0\u3604 \u3633 \u3591 \u3609 \u3637 \u3657 	python3 train_word2vec_model.py ThaiVocab ThaiVec.model ThaiVocab.vector\
\
Test Vector\
	- run \uc0\u3652 \u3615 \u3621 \u3660  test_word2vec.py\
\
Chatbot \uc0\u3649 \u3610 \u3610  Rules base\
	- run \uc0\u3652 \u3615 \u3621 \u3660  rulebase_chatbot.py}