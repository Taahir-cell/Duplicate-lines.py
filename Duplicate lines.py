OutputFile = open('UpdatedFile.txt ' "w")
inputFile = open('Repeated.txt', "r" )

lines_seen_so_far = set()
print("Eliminating duplicate lines....")

for line in inputFile:

if line not in lines_seen_so_far:

OutputFile.write(line)
lines_seen_so_far.add(line)

