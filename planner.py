from helper import find_next_lowest, read_csv
def Planner(filepath):
    table = read_csv(filepath)
    stagelist = []
    stageindex = 1
    while len(table) > 0:
        current_row = find_next_lowest(table)
        current_start_time = int(table[current_row][1])
        current_error = None
        best_stage = None
        best_error = None
        for stage in stagelist:
            if int(stage[-1][1]) < current_start_time:
                current_error = int(stage[-1][1]) - int(current_start_time)
                if best_error is None or current_error < best_error:
                    best_error = current_error
                    best_stage = stage
                break
        if best_stage is not None:
            best_stage.append(table[current_row])
        else:
            stagelist.append([table[current_row]])
        table.remove(table[current_row])
    for stage in stagelist:
        print("Stage " + str(stageindex) + " events:")
        for event in stage:
            print("\t" + str(event[0]) + "\t from\t" + str(event[1]) + "\tto\t" + str(event[2]))
        stageindex += 1
# filepath = "your_file_path_here.csv" 
# table = read_csv(filepath)
# stagelist = []
# stageindex = 1
# while len(table) > 0:
#     current_row = find_next_lowest(table)
#     current_start_time = int(table[current_row][1])
#     current_error = None
#     best_stage = None
#     best_error = None
#     for stage in stagelist:
#         if int(stage[-1][1]) < current_start_time:
#             current_error = int(stage[-1][1]) - int(current_start_time)
#             if best_error is None or current_error < best_error:
#                 best_error = current_error
#                 best_stage = stage
#             break
#     if best_stage is not None:
#         best_stage.append(table[current_row])
#     else:
#         stagelist.append([table[current_row]])
#     table.remove(table[current_row])
# for stage in stagelist:
#     print("Stage " + str(stageindex) + " events:")
#     for event in stage:
#         print("\t" + str(event[0]) + "\t from\t" + str(event[1]) + "\tto\t" + str(event[2]))
#     stageindex += 1
