# https://programming-25.mooc.fi/part-7/6-more-features

# In this exercise you will write your own programming language executor. You can use any techniques and skills you have learnt on this course thus far.

# The programs will consist of rows, and each row will be in one of the following formats:

#     PRINT [value]: prints the value
#     MOV [variable] [value]: assigns the value to the variable
#     ADD [variable] [value]: adds the value to the variable
#     SUB [variable] [value]: subtracts the value from the variable
#     MUL [variable] [value]: multiplies the variable by the value
#     [location]:: names a line of code, so it can be jumped to from elsewhere
#     JUMP [location]: jumps to the location specified
#     IF [condition] JUMP [location]: if the condition is true, jump to the location specified
#     END: finish execution

# The square brackets above are just a notation to signify operands; see below for usage examples.

# The program is executed line by line from the first line onwards. The execution ends when the executor comes across the command END, or when there are no more lines to execute.

# Each program has 26 pre-defined variables, named A to Z. Each variable has the value 0 when the program begins. The notation [variable] refers to one of these 26 variables.

# All the values processed by the program are integer numbers. The notation [value] refers either to a value stored in a variable, or an integer number typed in directly.

# The notation [location] refers to any name of a location which consists of lowercase letters a to z and/or numbers 0 to 9. Two different locations may not have the same name.

# The notation [condition] refers to any expression in the format [value] [comparison] [value], where [comparison] is one of the following operators: ==, !=, <, <=, > and >=.

# Please write a function named run(program), which takes a list containing the program commands as its argument. Each item on the list is a line of code in the program. The function should return a new list, which contains the results of the PRINT commands executed during the program's run.

# You may assume the function will only be given programs which are entirely in the correct format. You do not have to implement any input validation or error handling.

# ========================

from string import ascii_uppercase


def get_variables() -> dict: 
    variables_list = list(ascii_uppercase)
    variables_dict = {}

    for item in variables_list:
        variables_dict[item] = 0

    return variables_list, variables_dict


# def assignment(dictionary: dict, variable: str, value: str) -> str:
#    dictionary[variable] = value
#    return variable


# def addition(dictionary: dict, variable: str, value: str) -> str:
#    dictionary[variable] += value
#    return variable


# def subtraction(dictionary: dict, variable: str, value: str) -> str:
#     dictionary[variable] -= value
#     return variable


# def multiplication(dictionary: dict, variable: str, value: str) -> str:
#     dictionary[variable] *= value
#     return variable


def run(program: list) -> list:
    variables_list, variables_dict = get_variables()
    # print("variables_dict: ", variables_dict) # debug
    output_list = []
  
    basic_commands = ["PRINT", "END"]
    arithmetic_operations = ["MOV", "ADD", "SUB", "MUL"]
    control_flow_commands = ["IF", "JUMP", ":"]

    # print("program: ", program) # debug
    # iterate through each program
    for line in program:   
        # print("line: ", line) # debug

        # parse program
        parts = line.split(" ")
        # print("parts: ", parts) # debug
        command = parts[0]
        # print("command: ", command) # debug

        if command in basic_commands:

            if command == "PRINT":
                variable = parts[1]
                # print("variable: ", variable) # debug
                # print("outputlist BEFORE:", output_list) # debug
                output_list.append(variables_dict[variable])
                # print("outputlist AFTER:", output_list) # debug
                
            elif command == "END":
                break

        elif command in arithmetic_operations:
            variable = parts[1]
            # print("variable: ", variable) # debug
            if parts[2] in variables_list:
                input_value = int(variables_dict[parts[2]])
            else:
                input_value = int(parts[2])
            # print("input_value: ", input_value) # debug

            if command == "MOV":
                new_value = input_value
                # print("new_value: ", new_value) # debug
                variables_dict[variable] = new_value
                # print("variables_dict[variable]: ", variables_dict[variable]) # debug
                # print("variables_dict IS NOW: ", variables_dict) # debug
                
            elif command == "ADD":
                original_value = variables_dict[variable]
                # print("original_value: ", original_value) # debug
                new_value = original_value + input_value
                # print("new_value: ", new_value) # debug
                variables_dict[variable] = new_value
                # print("variables_dict[variable]: ", variables_dict[variable]) # debug
                # print("variables_dict IS NOW: ", variables_dict) # debug

            elif command == "SUB":
                original_value = variables_dict[variable]
                # print("original_value: ", original_value) # debug
                new_value = original_value - input_value
                # print("new_value: ", new_value) # debug
                variables_dict[variable] = new_value
                # print("variables_dict[variable]: ", variables_dict[variable]) # debug
                # print("variables_dict IS NOW: ", variables_dict) # debug

            elif command == "MUL":
                original_value = variables_dict[variable]
                # print("original_value: ", original_value) # debug
                new_value = original_value * input_value
                # print("new_value: ", new_value) # debug
                variables_dict[variable] = new_value
                # print("variables_dict[variable]: ", variables_dict[variable]) # debug
                # print("variables_dict IS NOW: ", variables_dict) # debug

    return output_list
            




# ========================
if __name__ == "__main__":
    program1 = []
    program1.append("MOV A 1")
    program1.append("MOV B 2")
    program1.append("PRINT A")
    program1.append("PRINT B")
    program1.append("ADD A B")
    program1.append("PRINT A")
    program1.append("END")
    result = run(program1)
    print(result)
