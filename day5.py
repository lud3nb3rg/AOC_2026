def mult_op_nine(n):
    return n * 9


def bksp(n):
    return n // 10


def substitute_one_nine(n):
    return int(str(n).replace("1", "9"))


def append_nine(n):
    return n * 10 + 9


def substitute_zero_six(n):
    return int(str(n).replace("0", "6"))


def mult_op_eight(n):
    return n * 8


def append_two(n):
    return n * 10 + 2


def divide_by_three(n):
    return n // 3


def octa(n):
    """
    replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
    """
    return int(f"{n:o}")


def part1():
    res = set()
    start = 0
    # Count the unique numbers reachable from 0 using at most three operations
    for op1 in [
        mult_op_nine,
        bksp,
        substitute_one_nine,
        append_nine,
        substitute_zero_six,
        mult_op_eight,
        append_two,
        divide_by_three,
        octa,
    ]:
        n1 = op1(start)
        res.add(n1)
        for op2 in [
            mult_op_nine,
            bksp,
            substitute_one_nine,
            append_nine,
            substitute_zero_six,
            mult_op_eight,
            append_two,
            divide_by_three,
            octa,
        ]:
            n2 = op2(n1)
            res.add(n2)
            for op3 in [
                mult_op_nine,
                bksp,
                substitute_one_nine,
                append_nine,
                substitute_zero_six,
                mult_op_eight,
                append_two,
                divide_by_three,
                octa,
            ]:
                n3 = op3(n2)
                res.add(n3)
    return sum(res)


def part2():
    # Unlimited number of presses but an op does nothing if the result exceeeds four digits.
    res = set()
    reachable_from_started = {}
    reachable_from_started[0] = True
    current = [0]

    while current:
        n = current.pop(0)
        for op in [
            mult_op_nine,
            bksp,
            substitute_one_nine,
            append_nine,
            substitute_zero_six,
            mult_op_eight,
            append_two,
            divide_by_three,
            octa,
        ]:
            result = op(n)
            if result < 10000 and result not in reachable_from_started:
                reachable_from_started[result] = True
                current.append(result)

    return sum(reachable_from_started)
