import os

ENTRY = (
    "Spoon chilli crisp over the steaming noodles so crunchy garlic and "
    "shallot, tingling Sichuan heat and fragrant red oil turn thin broth "
    "into a glossy, fiery sauce."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
