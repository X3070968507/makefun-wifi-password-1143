import os

# One line of Wi-Fi password comedy, within the 140-character gate:
# the sticky note under the router loses to Dad every time.
ENTRY = (
    "Dad changed our Wi-Fi password to 'password123' because the "
    "sticky note with the real password kept falling off the router."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
