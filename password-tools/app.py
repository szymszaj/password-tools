import subprocess
import random
import time
import argparse
import sys
import os
from tqdm import tqdm


def generate_passwords(count=100, length=8, no_symbols=True, no_uppercase=False):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    generator_path = os.path.join(script_dir, "generator.py")
    
    if not os.path.exists(generator_path):
        print(f"❌ Error: generator.py not found in {script_dir}")
        sys.exit(1)

    cmd = [sys.executable, generator_path, "-n", str(count), "-d", str(length)]
    if no_symbols:
        cmd.append("--bez-symboli")
    if no_uppercase:
        cmd.append("--bez-wielkich")

    print(f"🔧 Running generator: {' '.join(cmd)}")

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"❌ Generator error:\n{result.stderr}")
        sys.exit(1)

    passwords = []
    for line in result.stdout.splitlines():
        if line.strip().startswith("Hasło"):
            parts = line.split(":", 1)
            if len(parts) == 2:
                password = parts[1].strip()
                passwords.append(password)

    print(f"✅ Generated {len(passwords)} passwords.\n")
    return passwords


def brute_force_mode(target, passwords):
    print(f"💪 BRUTE-FORCE MODE (sequential)")
    print(f"Target password: '{target}' | Pool: {len(passwords)} passwords")
    print("-" * 60)

    start = time.time()
    
    with tqdm(total=len(passwords), desc="Attempts", unit="pwd", ncols=70) as pbar:
        for attempt, candidate in enumerate(passwords, 1):
            print(f"\n  [{attempt:>4}/{len(passwords)}] Trying: {candidate}")
            pbar.update(1)

            if candidate == target:
                elapsed = time.time() - start
                print(f"\n{'=' * 60}")
                print(f"✅ PASSWORD FOUND after {attempt} attempts in {elapsed:.3f}s!")
                print(f"   Password: {candidate}")
                print(f"{'=' * 60}\n")
                return True

    elapsed = time.time() - start
    print(f"\n{'=' * 60}")
    print(f"❌ Password not found in pool of {len(passwords)} passwords. Time: {elapsed:.2f}s")
    print(f"{'=' * 60}\n")
    return False


def random_mode(target, passwords, max_attempts=None):
    if max_attempts is None:
        max_attempts = len(passwords) * 3

    print(f"🎲 RANDOM MODE (max {max_attempts} attempts from {len(passwords)} passwords)")
    print(f"Target password: '{target}'")
    print("-" * 60)

    checked = set()
    start = time.time()

    with tqdm(total=max_attempts, desc="Attempts", unit="pwd", ncols=70) as pbar:
        for attempt in range(1, max_attempts + 1):
            candidate = random.choice(passwords)
            
            print(f"\n  [{attempt:>4}] Trying: {candidate}")
            pbar.update(1)

            if candidate == target:
                elapsed = time.time() - start
                print(f"\n{'=' * 60}")
                print(f"✅ PASSWORD FOUND after {attempt} attempts in {elapsed:.3f}s!")
                print(f"   Password: {candidate}")
                print(f"{'=' * 60}\n")
                return True

            checked.add(candidate)
            if len(checked) == len(passwords):
                print(f"\n⚠️ Entire pool checked ({len(passwords)} unique passwords), not found.")
                break

    elapsed = time.time() - start
    print(f"\n{'=' * 60}")
    print(f"❌ Password not found after {max_attempts} random attempts. Time: {elapsed:.2f}s")
    print(f"{'=' * 60}\n")
    return False


def main():
    parser = argparse.ArgumentParser(
        description="🔓 Password Cracker – uses generator.py as source",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument('password', nargs='?', default=None,
                        help='Password to crack (empty = interactive mode)')
    parser.add_argument('-t', '--mode', choices=['brute', 'random'], default='brute',
                        help='Attack mode:\n'
                             '  brute  – sequential (default)\n'
                             '  random – random from pool')
    parser.add_argument('-n', '--count', type=int, default=50,
                        help='Number of passwords to generate (default: 50)')
    parser.add_argument('--max', type=int, default=None,
                        help='Max random attempts (random mode only)')

    args = parser.parse_args()

    target = args.password
    if not target:
        print("🔓 Password Cracker")
        print("=" * 60)
        target = input("Enter password to crack: ").strip()
        if not target:
            print("No password provided!")
            return

    print("\n" + "=" * 60)
    print("⚠️ Educational tool – use only your own passwords!")
    print("=" * 60 + "\n")

    passwords = generate_passwords(
        count=args.count,
        length=len(target),
        no_symbols=True,
        no_uppercase=False
    )

    if not passwords:
        print("❌ Generator did not return any passwords.")
        return

    if target not in passwords:
        passwords.append(target)

    if args.mode == 'brute':
        brute_force_mode(target, passwords)
    else:
        random_mode(target, passwords, args.max)


if __name__ == "__main__":
    main()