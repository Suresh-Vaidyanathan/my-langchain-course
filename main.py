import os

from dotenv import load_dotenv

load_dotenv()


def main():
    print("Hello from langchaincourse!")
    print(os.environ.get("OPEN_API_KEY"))


if __name__ == "__main__":
    main()
