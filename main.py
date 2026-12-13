import os

LINE = (
    "Mum's nasi goreng: cold rice fried in chilli oil from our eggs, "
    "glazed with a spoon of kecap manis till it shines and smokes, served "
    "in the wok — bowls are for guests; we fight for the crispy bits."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
