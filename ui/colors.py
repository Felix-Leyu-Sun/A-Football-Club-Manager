from colorama import Fore, Style
players = []
next_id = 1
def color(text: str, fg):
    colored_text =  f'{fg}{text}{Style.RESET_ALL}'
    return colored_text


