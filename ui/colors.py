from colorama import Fore, Style, just_fix_windows_console


def color(text: str, fg):
    return f'{fg}{text}{Style.RESET_ALL}'
