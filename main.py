# Entry program for a make.fun one-line contest.
LINE = "My display said '1 minute left' 14 minutes ago. I lie about time; you lie about separating lights and darks. We are even."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
