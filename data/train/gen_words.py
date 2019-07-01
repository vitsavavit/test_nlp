filenames = ['articleOut','encOut','newOut','novelOut']

len = 108
i=1
while (i <= len):
    filenames.append('enc_{}.txt'.format(i))
    i+=1
with open('encOut', 'w') as outfile:
    for fname in filenames:
        with open(fname) as infile:
            for line in infile:
                outfile.write(line)
