import csv

def read_csv(path):
	with open(path, newline='') as csvfile:
		reader = csv.reader(csvfile, delimiter= ' ')
		table = list(reader)
	return table

def find_next_lowest(table):
    # Find the next lowest value in the table
    lowest = None
    lowest_row = None
    row_index = 0
    for row in table:
        if row[1] is not None and (lowest is None or row[1] < lowest):
            lowest = row[1]
            lowest_row = row_index
        row_index += 1
    return lowest_row
