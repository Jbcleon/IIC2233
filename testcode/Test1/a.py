def print_items(items) -> None:
    print("> Items para elegir:")
    for i in range(len(items)):
        print(
            f'{i+1}) {items[i].nombre}: ${items[i].precio} / {items[i].puntos} puntos')
