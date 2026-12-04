with open ("day_4/input.txt", "r") as f:
    barcodes = [line.strip() for line in f.readlines()]


def segment_and_pad_barcode(barcode: str, segment_length: int) -> list:
    """Divide a string into segments of specified length. If the final segment is shorter than the others
    (i.e. barcode length % segment length != 0) append "?"s """

    segments = [barcode[0+i:segment_length+i] for i in range(0, len(barcode), segment_length)]

    if len(barcode) % segment_length != 0:
        segments[-1] = segments[-1] + ((segment_length - len(segments[-1])) * "?")
    
    return segments


def list_check(ls: list):
    """check whether a list of characters contains either
    - one distinct character, or
    - two distinct characters including "?" """

    s = set(ls)
    if len(s) == 1 or (len(s) == 2 and "?" in s):
        return True
    return False

def min_instructions(barcode: str):
    """Get the minimum number of instructions required to produce a barcode."""

    for n in range(1, len(barcode) + 1):
        segments = segment_and_pad_barcode(barcode, n)

        n_instructions = True

        for i in range(n):
            if not list_check([segment[i] for segment in segments]):
                n_instructions = False
                break

        if n_instructions:
            return n


def solve_part_1():
    total_instructions = 0       
    for barcode in barcodes:
        total_instructions += min_instructions(barcode)
    return total_instructions


def solve_part_2():
    real_barcode = ''.join(barcodes)
    return min_instructions(real_barcode)


print(solve_part_1())
print(solve_part_2())
