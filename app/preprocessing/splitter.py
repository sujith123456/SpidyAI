SEPARATORS = [
    " and ",
]

def split_commands(command):

    commands = [command]

    for separator in SEPARATORS:
        new_commands = []

        for cmd in commands:
            new_commands.extend(cmd.split(separator))

        commands = new_commands

    return [cmd.strip() for cmd in commands if cmd.strip()]