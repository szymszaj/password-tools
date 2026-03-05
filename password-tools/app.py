import subprocess
import random
import time
import argparse
import sys
import os


def detect_charset(target):
    """Automatycznie wykryj zestaw znaków na podstawie hasła."""
    has_lower = any(c.islower() for c in target)
    has_upper = any(c.isupper() for c in target)
    has_digit = any(c.isdigit() for c in target)
    has_symbol = any(not c.isalnum() for c in target)
    return has_lower, has_upper, has_digit, has_symbol


def generate_passwords(count, length, has_lower, has_upper, has_digit, has_symbol):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    generator_path = os.path.join(script_dir, "generator.py")

    if not os.path.exists(generator_path):
        print(f"❌ Error: generator.py not found in {script_dir}")
        sys.exit(1)

    cmd = [sys.executable, generator_path, "-n", str(count), "-d", str(length)]

    # Wyłącz to czego NIE MA w haśle – żeby generator nie marnował miejsca
    if not has_symbol:
        cmd.append("--bez-symboli")
    if not has_upper:
        cmd.append("--bez-wielkich")

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"❌ Generator error:\n{result.stderr}")
        sys.exit(1)

    passwords = []
    for line in result.stdout.splitlines():
        if line.strip().startswith("Hasło"):
            parts = line.split(":", 1)
            if len(parts) == 2:
                passwords.append(parts[1].strip())

    return passwords


def crack(target, count_per_round, mode):
    total_attempts = 0
    round_num = 0
    start_total = time.time()

    has_lower, has_upper, has_digit, has_symbol = detect_charset(target)

    charset_info = []
    if has_lower: charset_info.append("małe litery")
    if has_upper: charset_info.append("wielkie litery")
    if has_digit: charset_info.append("cyfry")
    if has_symbol: charset_info.append("symbole")

    print(f"\n🎯 Cel: '{target}' | Długość: {len(target)}")
    print(f"🔍 Wykryty zestaw znaków: {', '.join(charset_info)}")
    print(f"🔁 Tryb: {mode.upper()} | Haseł na rundę: {count_per_round}")
    print(f"⚠️  Zatrzymaj: Ctrl+C")
    print("=" * 60)

    while True:
        round_num += 1

        passwords = generate_passwords(
            count=count_per_round,
            length=len(target),
            has_lower=has_lower,
            has_upper=has_upper,
            has_digit=has_digit,
            has_symbol=has_symbol
        )

        if not passwords:
            print("❌ Generator nie zwrócił haseł, próbuję ponownie...")
            continue

        print(f"\n🔄 Runda {round_num} | Wygenerowano {len(passwords)} haseł")
        print("-" * 60)

        pool = random.sample(passwords, len(passwords)) if mode == 'random' else passwords

        for candidate in pool:
            total_attempts += 1
            elapsed = time.time() - start_total
            print(f"  [Łącznie: {total_attempts:>6} | Runda {round_num:>3} | {elapsed:.1f}s] → {candidate}")

            if candidate == target:
                print(f"\n{'=' * 60}")
                print(f"✅ ZNALEZIONE!")
                print(f"   Hasło  : {candidate}")
                print(f"   Próby  : {total_attempts}")
                print(f"   Rundy  : {round_num}")
                print(f"   Czas   : {elapsed:.3f}s")
                print(f"{'=' * 60}\n")
                return


def main():
    parser = argparse.ArgumentParser(
        description="🔓 Zgadywacz haseł – realistyczny atak",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument('password', nargs='?', default=None,
                        help='Hasło do zgadnięcia')
    parser.add_argument('-t', '--mode', choices=['brute', 'random'], default='brute',
                        help='Tryb: brute = po kolei | random = losowo')
    parser.add_argument('-n', '--count', type=int, default=200,
                        help='Haseł na rundę (domyślnie: 200)')

    args = parser.parse_args()

    target = args.password
    if not target:
        print("🔓 Zgadywacz haseł")
        print("=" * 60)
        target = input("Podaj hasło do zgadnięcia: ").strip()
        if not target:
            print("Nie podano hasła!")
            return

    print("\n" + "=" * 60)
    print("⚠️  Narzędzie edukacyjne – tylko własne hasła!")
    print("=" * 60)

    try:
        crack(target, args.count, args.mode)
    except KeyboardInterrupt:
        print("\n\n🛑 Zatrzymano przez użytkownika.")


if __name__ == "__main__":
    main()