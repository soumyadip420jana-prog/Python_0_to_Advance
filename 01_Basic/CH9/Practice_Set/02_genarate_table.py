
def fun(n):
    table = ""

    for i in range(1, 11):
        table += f"{n} X {i} = {n*i}\n"

    with open(f"Basic/CH9/Practice_Set/tables/table_{n}.txt", "w") as f:
        f.write(table)


for i in range(2, 21):
    fun(i)
