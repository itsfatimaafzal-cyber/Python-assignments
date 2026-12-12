#5.18 using filter, map and sum
numbers = list(range(2, 11))

total_triples = sum(
    map(
        lambda x: x * 3,
        filter(lambda x: x % 2 == 0, numbers),
    )
)

print("Total of triples (filter/map/sum):", total_triples)


#reimplementated with a list comprehension and sum
numbers = list(range(2, 11))

total_triples_lc = sum([x * 3 for x in numbers if x % 2 == 0])

print("Total of triples (list comprehension):", total_triples_lc)