import gensim
model = gensim.models.Word2Vec.load("ThaiVec.model")

print(model.most_similar("ฮา"))
