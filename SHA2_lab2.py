import subprocess

TEXT = "Hello, OpenSSL!"
OPENSSL_PATH = r"C:\Program Files\OpenSSL-Win64\bin\openssl.exe"


def sha1_openssl(data: str) -> str:
    result = subprocess.run(
        [OPENSSL_PATH, "dgst", "-sha1"],
        input=data.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode("utf-8"))

    return result.stdout.decode("utf-8").strip()


def sha2_openssl(data: str, algo: str = "sha256") -> str:
    result = subprocess.run(
        [OPENSSL_PATH, "dgst", f"-{algo}"],
        input=data.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode("utf-8"))

    return result.stdout.decode("utf-8").strip()


if __name__ == "__main__":
    try:
        print("Input:", TEXT)
        print()

        print("SHA-1:")
        print(sha1_openssl(TEXT))
        print()

        print("SHA-2 (SHA-256):")
        print(sha2_openssl(TEXT, "sha256"))
        print()

        print("SHA-2 (SHA-512):")
        print(sha2_openssl(TEXT, "sha512"))

    except Exception as e:
        print("Error:", e)
