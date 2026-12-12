"""Run the native desktop game with disposable, isolated Combat Training data."""
from pathlib import Path
import argparse
import subprocess
import tempfile


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", type=Path, default=root / "build-release" / "KisakBlack.exe")
    exe = parser.parse_args().exe.resolve()
    work = root / "build-re" / "multiplayer"
    work.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=work, prefix="training-") as temp:
        home = Path(temp)
        profile = home / "training_mp.dat"
        log = home / "main" / "console_mp.log"
        startup = subprocess.STARTUPINFO()
        startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startup.wShowWindow = subprocess.SW_HIDE

        def run(*commands, service="1"):
            log.unlink(missing_ok=True)
            subprocess.run([
                exe, "+set", "fs_h", home.as_posix(), "+set", "r_fullscreen", "0",
                "+set", "r_mode", "1280x720", "+set", "logfile", "2",
                "+set", "live_service", service, "+set", "onlinegame", "1",
                "+set", "xblive_basictraining", "1",
                "+readStats", *commands, "+statGetByNameInDvar", "RANKXP", "profileTestXP",
                "+profileTestXP", "+statReadDDL", "cacloadouts", "customclass1", "primary",
                "+uploadStats", "+quit",
            ], cwd=exe.parent, startupinfo=startup, check=True, timeout=90)
            output = log.read_text(errors="replace")
            print("\n".join(line for line in output.splitlines() if any(
                key in line for key in ("profileTestXP", "training profile", "Training profile", "DDL:")))[-1200:])
            return output

        fresh = run("+statSetByName", "RANKXP", "1234", "+statWriteDDL",
                    "cacloadouts", "customclass1", "primary", "63", service="0")
        assert 'live_service "0"' in fresh
        assert profile.stat().st_size == 0xA000
        loaded = run()
        assert "Loaded local Combat Training profile" in loaded
        assert '"profileTestXP" is: "1234^7"' in loaded
        assert "Domain is integer. Value is 63." in loaded
        offline = run(service="0")
        assert "Domain is integer. Value is 63." in offline
        assert '"profileTestXP" is: "1234^7"' in offline
        original = profile.read_bytes()
        # Changing the non-training bank must leave the training profile alone.
        run("+xblive_basictraining", "0", "+statSetByName", "RANKXP", "5678",
            "+xblive_basictraining", "1")
        assert profile.read_bytes() == original
        for damaged in (original[:-1], original + b"x", original[:-1] + bytes([original[-1] ^ 1])):
            profile.write_bytes(damaged)
            assert "Invalid or incompatible training profile" in run()
            assert profile.read_bytes() == damaged
        print("PASS: native XP and class slot reload, damaged file preservation")


if __name__ == "__main__":
    main()
