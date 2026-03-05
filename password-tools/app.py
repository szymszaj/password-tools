import itertools
import string
import time
import argparse


def get_charset(target):
    """Dobierz zestaw znaków na podstawie hasła."""
    chars = ""
    if any(c.islower() for c in target):
        chars += string.ascii_lowercase
    if any(c.isupper() for c in target):
        chars += string.ascii_uppercase
    if any(c.isdigit() for c in target):
        chars += string.digits
    if any(not c.isalnum() for c in target):
        chars += string.punctuation
    # fallback jeśli nic nie wykryto
    if not chars:
        chars = string.ascii_lowercase + string.digits
    return chars


def brute_force(target):
    chars = get_charset(target)
    length = len(target)

    # Oblicz ile kombinacji łącznie
    total = len(chars) ** length

    charset_info = []
    if any(c.islower() for c in target): charset_info.append("małe litery")
    if any(c.isupper() for c in target): charset_info.append("wielkie litery")
    if any(c.isdigit() for c in target): charset_info.append("cyfry")
    if any(not c.isalnum() for c in target): charset_info.append("symbole")

    print(f"\n🎯 Cel           : '{target}'")
    print(f"📏 Długość       : {length}")
    print(f"🔤 Zestaw znaków : {', '.join(charset_info)} ({len(chars)} znaków)")
    print(f"🔢 Kombinacji    : {total:,}")
    print(f"⚠️  Zatrzymaj     : Ctrl+C")
    print("=" * 60)

    start = time.time()
    attempt = 0

    for combo in itertools.product(chars, repeat=length):
        candidate = ''.join(combo)
        attempt += 1

        # Pokaż postęp co 10000 prób żeby terminal nie zwalniał
        if attempt % 10_000 == 0:
            elapsed = time.time() - start
            percent = (attempt / total) * 100
            print(f"  [{attempt:>10,} / {total:,} | {percent:.2f}% | {elapsed:.1f}s] → {candidate}")
        else:
            print(f"  [{attempt:>10,}] → {candidate}")

        if candidate == target:
            elapsed = time.time() - start
            print(f"\n{'=' * 60}")
            print(f"✅ ZNALEZIONE!")
            print(f"   Hasło  : {candidate}")
            print(f"   Próby  : {attempt:,} / {total:,}")
            print(f"   Czas   : {elapsed:.3f}s")
            print(f"{'=' * 60}\n")
            return


def main():
    parser = argparse.ArgumentParser(
        description="🔓 Brute-force – sprawdza WSZYSTKIE kombinacje, znajdzie na 100%",
    )
    parser.add_argument('password', nargs='?', default=None,
                        help='Hasło do zgadnięcia')

    args = parser.parse_args()

    target = args.password
    if not target:
        print("🔓 Zgadywacz haseł (brute-force)")
        print("=" * 60)
        target = input("Podaj hasło do zgadnięcia: ").strip()
        if not target:
            print("Nie podano hasła!")
            return

    print("\n" + "=" * 60)
    print("⚠️  Narzędzie edukacyjne – tylko własne hasła!")
    print("=" * 60)

    try:
        brute_force(target)
    except KeyboardInterrupt:
        print("\n\n🛑 Zatrzymano przez użytkownika.")


if __name__ == "__main__":
    main()