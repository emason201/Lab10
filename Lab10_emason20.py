'''
Word Count
Ethan Mason
10/30/25
This code will allow user to input a file and then have a word count for how often each word appears.
'''
from pathlib import Path
def printWds(data):
    for x in sorted(data.keys()):
        print(x, ":", data[x])

def wordFreq(fptr):
    freq = {}
    punctChar = (".", ",", "!", "?", ";", ":", "'", '"', "(", ")", "-", "_", "[", "]", "{", "}", "—")
    line = fptr.readline()
    while line:
        for c in punctChar:
            line = line.replace(c, "")
        words = line.split()
        for words in words:
            tmp = words.lower()
            freq[tmp] = freq.get(tmp, 1) + 1
        line = fptr.readline()
    return freq


def main():
    try:
        filename = input("Enter filename: ").strip()
        path = Path(__file__).parent / filename  
        with path.open("r") as f:
            data = wordFreq(f)
        printWds(data)
    except FileNotFoundError:
        print("File not found")

main()