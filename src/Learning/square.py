
def main():

    a = int(input("What's the height? "))
    b = int(input("What's the width? "))

    print_square(a, b)


def print_square(x, y):

    # For each row
    for i in range(x):

        # For each column
        for j in range(y):

            # Print #
            print("#", end="")

        # Move to the next line
        print()


main()
