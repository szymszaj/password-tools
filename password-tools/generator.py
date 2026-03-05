import random
import string
import argparse

def generuj_haslo(dlugosc=12, wielkie=True, cyfry=True, symbole=True):
    znaki = string.ascii_lowercase

    if wielkie:
        znaki += string.ascii_uppercase
    if cyfry:
        znaki += string.digits
    if symbole:
        znaki += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    if not znaki:
        print("Błąd: musisz wybrać przynajmniej jeden typ znaków!")
        return None

    haslo = []
    haslo.append(random.choice(string.ascii_lowercase))
    if wielkie:
        haslo.append(random.choice(string.ascii_uppercase))
    if cyfry:
        haslo.append(random.choice(string.digits))
    if symbole:
        haslo.append(random.choice("!@#$%^&*()_+-=[]{}|;:,.<>?"))

    while len(haslo) < dlugosc:
        haslo.append(random.choice(znaki))

    random.shuffle(haslo)
    return ''.join(haslo)


def main():
    parser = argparse.ArgumentParser(
        description="🔐 Generator haseł",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument('-d', '--dlugosc', type=int, default=12,
                        help='Długość hasła (domyślnie: 12)')
    parser.add_argument('-n', '--ilosc', type=int, default=1,
                        help='Ile haseł wygenerować (domyślnie: 1)')
    parser.add_argument('--bez-wielkich', action='store_true',
                        help='Wyłącz wielkie litery')
    parser.add_argument('--bez-cyfr', action='store_true',
                        help='Wyłącz cyfry')
    parser.add_argument('--bez-symboli', action='store_true',
                        help='Wyłącz symbole specjalne')

    args = parser.parse_args()

    print("\n🔐 Generator haseł")
    print("=" * 40)
    print(f"Długość: {args.dlugosc} | Ilość: {args.ilosc}")
    print(f"Wielkie litery: {'❌' if args.bez_wielkich else '✅'} | "
          f"Cyfry: {'❌' if args.bez_cyfr else '✅'} | "
          f"Symbole: {'❌' if args.bez_symboli else '✅'}")
    print("=" * 40)

    for i in range(1, args.ilosc + 1):
        haslo = generuj_haslo(
            dlugosc=args.dlugosc,
            wielkie=not args.bez_wielkich,
            cyfry=not args.bez_cyfr,
            symbole=not args.bez_symboli
        )
        if haslo:
            print(f"Hasło {i:>2}: {haslo}")

    print("=" * 40)


if __name__ == "__main__":
    main()