def get_num_words(file_content):
    words = file_content.split()
    return len(words)

def get_char_count(file_content):
    #Empty dict to store the char count and their respective char
    char_count = {} 

    for char in file_content:
        #Makes all chars lowercase
        char = char.lower()

        #Checks whether chars is already in the dict 'char_count' or not
        if char in char_count:
            char_count[char] += 1

        else:
            char_count[char] = 1

    return char_count

def sort_key(dict):
    return dict['num']

def get_sort_dict(char_count):
    final_sorted_list = []

    for k,v in char_count.items():
        final_sorted_list.append({"char": k, "num": v})
    
    final_sorted_list.sort(reverse=True, key=sort_key)
    
    return final_sorted_list
