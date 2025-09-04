# assignment1/wordCount.py

import argparse

def countLines(text):
    return len(text.splitlines())

def countWords(text):
    return len(text.split())

def countCharacters(text):
    return len(text)

def process_file(filename):
    with open(filename, 'r') as file:
        return file.read()

def main():
    parser = argparse.ArgumentParser(description="Count lines, words, and characters in a file.")
    parser.add_argument("filename", help="File to be processed")

    parser.add_argument("-l", "--lines", action="store_true", help="Count lines")
    parser.add_argument("-w", "--word", action="store_true", help="Count words")
    parser.add_argument("-c", "--char", action="store_true", help="Count characters")

    args = parser.parse_args()

    content = process_file(args.filename)

    show_all = not (args.lines or args.word or args.char)

    results = []
    if args.lines or show_all:
        results.append(str(countLines(content)))
    if args.word or show_all:
        results.append(str(countWords(content)))
    if args.char or show_all:
        results.append(str(countCharacters(content)))

    results.append(args.filename)
    print("\t".join(results))

if __name__ == "__main__":
    main()
