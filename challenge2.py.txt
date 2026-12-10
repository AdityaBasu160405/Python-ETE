def simulate_josephus(n, k):
    participants = list(range(1, n + 1))
    elimination_order = []
    index = 0
    round_num = 1

    print("========== JOSEPHUS SURVIVAL GAME ==========")
    print("Initial Participants:")
    print(f"{participants}\n")

    while len(participants) > 1:
        index = (index + k - 1) % len(participants)
        eliminated = participants.pop(index)
        elimination_order.append(eliminated)
        print(f"Round {round_num}: Participant {eliminated} eliminated")
        round_num += 1

    print("\nElimination Order:")
    print(elimination_order)
    print(f"\nTotal Participants Eliminated: {len(elimination_order)}")
    print(f"\nWinner: Participant {participants[0]}")
    print("===========================================")


def main():
    try:
        n = int(input("Enter number of participants: "))
        k = int(input("Enter elimination interval: "))
        if n < 1 or k < 1:
            raise ValueError
        simulate_josephus(n, k)
    except ValueError:
        print("Please enter positive integers for participants and interval.")


if __name__ == "__main__":
    main()