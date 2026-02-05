from lib.utils import sort


if __name__ == '__main__':
    try:
        w = float(input("Enter width (cm): "))
        h = float(input("Enter height (cm): "))
        l = float(input("Enter length (cm): "))
        m = float(input("Enter mass (kg): "))
        result = sort(w, h, l, m)
        print(f"Package category: {result}")
    except ValueError as e:
        print(f"Error: {e}")
    except ValueError:
        print("Error: Invalid input. Please enter numeric values.")
