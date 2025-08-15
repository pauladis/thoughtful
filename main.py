def sort(width,  height, length, mass):

    def is_heavy(mass):
        return mass >= 20

    def is_bulky(width,  height, length):
        if max(width,  height, length) >= 150:
            return True
        return (width * height * length) >= 1000000

    heavy = is_heavy(mass)
    bulk = is_bulky(width,  height, length)

    if heavy and bulk:
        return "REJECTED"
    elif heavy or bulk:
        return "SPECIAL"
    else:
        return "STANDARD"