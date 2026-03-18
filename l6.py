rectangle = {"width" : 7, "height" : 6, "color" : "blue", "coords" : [[0,6], [7,0]]}
#
# print(rectangle["height"])
# print(rectangle["coords"][1])
# print(rectangle.get("area"))
# print(rectangle.get("width"))
# if rectangle.get("area") == None:
#     rectangle["area"] = rectangle["width"] * rectangle["height"]
# print(rectangle["area"])
# print(rectangle)

def change_coords(x1, y1, x2, y2, dict):
    dict["coords"] = [[x1, x2],[y1, y2]]
    dict["width"] = abs(x2 - x1)
    dict["height"] = abs(y2 - y1)
    return dict

figures = [{"width" : 7, "height" : 6, "color" : "blue", "coords" : [[0,6], [7,0]]},
           {"width" : 10, "height" : 5, "color" : "blue", "coords" : [[0,5], [10,0]]}]

change_coords(1, 7, 4, 4, rectangle)
print(rectangle)