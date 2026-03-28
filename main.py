#Import the 'get_num_words', 'get_char_count', and 'get_sort_dict' functions from the 'stats.py' file
from stats import get_num_words
from stats import get_char_count
from stats import get_sort_dict

#Importing the sys module
import sys

#Function that read the file's content
def get_book_text(path):
    with open(path) as file:
        file_content = file.read()
    
    return file_content

#Main class
def main():

    #Safe guard to ensure the file path is passed as argument when running the script
    if len(sys.argv) < 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)

    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {sys.argv[1]}...')
    file_content = get_book_text(sys.argv[1])
    num_words = get_num_words(file_content)
    print('----------- Word Count ----------')
    print(f'Found {num_words} total words')
    print('--------- Character Count -------')
    num_chars = get_char_count(file_content)
    # print(num_chars)
    sorted_result = get_sort_dict(num_chars)

    for char in sorted_result:
        final_char = char['char']
        final_num = char['num']

        if not final_char.isalpha():
            continue
        else:
            print(f'{final_char}: {final_num}')
    

if __name__ == '__main__':
    main()



