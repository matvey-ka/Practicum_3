N = int(input())
C = int(input())
K = int(input())
records_per_page = N * C
page = (K - 1) // records_per_page + 1
position_in_page = (K - 1) % records_per_page
column = position_in_page // N + 1
row = position_in_page % N + 1
print(f'страница {page} столбец {column} строка {row}')