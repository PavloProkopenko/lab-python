#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def ukrainian_latin_sort(words):
    def get_sort_key(word):
        if not word:
            return (0, word)
        
        first_char = word[0].lower()
        
        ukrainian_chars = 'абвгґдеєжзиіїйклмнопрстуфхцчшщьюя'
        
        if first_char in ukrainian_chars:
            return (1, word.lower()) 
        else:
            return (2, word.lower())
    
    return sorted(words, key=get_sort_key)

def main():
    words_list = [
        'English',      
        'інформація',   
        'android',      
        'Windows',      
        'Добрий день',  
        'матриця',      
        'актова зала',  
        'біоресурси',   
        'єдиний',       
        'кава',         
        'Інтернет',     
        'Їжак',         
        'Європа',       
        'ідея',         
        'їжа',          
        'ємність'       
    ]
    
    print("Заданий список:")
    print(words_list)
    print()
    
    sorted_list = ukrainian_latin_sort(words_list)
    
    print("Відсортований список:")
    print(sorted_list)

if __name__ == "__main__":
    main()
