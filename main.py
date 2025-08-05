from client import GenderizeClient


def main() -> None:
    client = GenderizeClient()

    result = client.get_gender("Alice")
    if result:
        print(f"{result['name']} is likely {result['gender']} with {int(result['probability'] * 100)}% confidence.")
    else:
        print("Could not fetch gender for Alice.")

    names = ["John", "Emma", "Sasha", "Taylor"]
    results = client.get_multiple_genders(names)

    for person in results:
        gender = person.get("gender", "unknown")
        probability = int(float(person.get("probability", 0)) * 100)
        print(f"{person['name']}: {gender} ({probability}% confidence)")


if __name__ == "__main__":
    main()
