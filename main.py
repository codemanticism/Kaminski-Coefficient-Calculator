from math import *
from string import ascii_uppercase
import sys
def log_no_nan(x):
    if isnan(x) == False:
        return log(x)
    return float("nan")
def max_no_nan(x, y):
    if isnan(x) == False:
        if isnan(y) == False:
            return max(x, y)
    return float("nan")
def min_no_nan(x, y):
    if isnan(x) == False:
        if isnan(y) == False:
            return min(x, y)
    return float("nan")
def average(array):
    some_sum = 0
    length = 0
    for item in array:
        if isnan(item) == False:
            some_sum += item
            length += 1
    if length == 0:
        return float('NaN')
    return some_sum / length
def geometric_mean(array):
    product = 1
    length = 0
    for item in array:
        if isnan(item) == False:
            product *= item
            length += 1
    if length == 0:
        return float('NaN')
    elif product < 0:
        return 0
    return product ** ( 1 / ( length ) )
def save_to_a_file(dictionary, names):
    keys = list(dictionary.keys())
    string = "<html><body><table><tr><th>Country</th><th>"
    string += "</th><th>".join(names)
    string += "</th><th>Index</th></tr>"
    another_string = "Name, Index\n"
    for item in keys:
        string += "<tr><th>"
        string += item
        #print("@", dictionary[item], "@")
        string += "</th>"
        some_integer = 0
        another_string += item + ", "
        some_sum = 0
        some_count = 0
        for item_of_dictionary in dictionary[item]:
            string += "<th>"
            if len(item_of_dictionary) >= 2:
                a_sum = 0
                counter = 0
                for item_of_dictionary_2 in dictionary[item]:
                    if len(item_of_dictionary_2) >= 2:
                        if item_of_dictionary[1] != item_of_dictionary_2[1]:
                            a_sum += item_of_dictionary_2[1]
                            counter += 1
                if counter == 0:
                    continue
                smaller_value = min(item_of_dictionary[1], a_sum / counter)
                bigger_value = max(item_of_dictionary[1], a_sum / counter)
                some_sum += (smaller_value / bigger_value)
                some_count += 1
                string += str(item_of_dictionary[0]) + " (" + str(item_of_dictionary[1]) + ")"
            else:
                some_count = 0
                string += '-'
                break
        if some_count == 0:
            some_string = "-"
        else:
            some_string = str(some_sum / some_count)
        another_string += some_string
        string += "<th>" + some_string + "</th>"
        string += "</tr>"
        another_string += "\n"
    string += "</table></body></html>"
    new_file_save = open("data.csv", "w")
    new_file_save.write(another_string)
    new_file_save.close()
    file_save = open("table.html", "w")
    file_save.write(string)
    file_save.close()
def do_nothing():
    return
def merge(list_of_arrays, conditions, functions):
    some_set = set()
    dictionary = {}
    for array in list_of_arrays:
        keys = list(array.keys())
        for key in keys:
            some_set.add( key )
            dictionary[key] = []
    an_integer = 0
    for array in list_of_arrays:
        keys = list(array.keys())
        for item in some_set:
            an_array = []
            try:
                print(item)
                generate_float = float(array[item])
                an_array = [generate_float]
                if_it_is_going_to_do_it = False
                to_be_resolved = conditions[an_integer].replace("x", array[item])
                boolean = eval(to_be_resolved)
                if boolean:
                    if_it_is_going_to_do_it = True
                if if_it_is_going_to_do_it:
                    #print(functions[an_integer])
                    to_be_resolved = functions[an_integer].replace("X", array[item])
                    try:
                        result = eval(to_be_resolved)
                        an_array.append( result )
                    except:
                        do_nothing()
            except:
                do_nothing()
            dictionary[item].append(an_array)
        an_integer += 1
    return dictionary
def deal_with(file_name):
    file_open = open(file_name, "r")
    file_text = file_open.read()
    file_open.close()
    comma_number = 0
    line_number = 0
    previous_comma = 0
    integer = 0
    dictionary = {}
    condition = ""
    function = ""
    name = ""
    for letter in file_text:
        if letter == '\n':
            line_number += 1
            comma_number = 0
        elif letter == ',':
                comma_number += 1
                if line_number >= 1:
                    if comma_number == 2:
                        trying = file_text.find('\n', integer + 1)
                        if trying == -1:
                            trying = len(file_text)
                        dictionary[ file_text[ (previous_comma + 1) : integer] ] = file_text[ (integer + 1) : trying]
                else:
                    if comma_number == 2:
                        trying = file_text.find(',', integer + 1)
                        if trying == -1:
                            trying = len(file_text)
                        name = file_text[ (integer + 1) : trying]
                    elif comma_number == 3:
                        trying = file_text.find(',', integer + 1)
                        condition = file_text[(integer + 1):trying]
                        another_trying = file_text.find('\n', trying + 1)
                        function = file_text[(trying + 1):another_trying]
                previous_comma = integer
        integer += 1
    return [name,dictionary,condition,function]
if __name__ == "__main__":
    if len(sys.argv) > 1:
        a_list = []
        names = []
        conditions = []
        functions = []
        for number in range(1,len(sys.argv)):
            attributes = deal_with(sys.argv[number])
            functions.append( attributes[3] )
            conditions.append( attributes[2] )
            a_list.append( attributes[1] )
            names.append( attributes[0] )
        save_to_a_file(merge(a_list, conditions, functions), names)
    else:
        print("No arguments provided.")
