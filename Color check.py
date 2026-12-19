
color1 = (
    int(input()),
    int(input()),
    int(input())
)
color2 = (
    int(input()),
    int(input()),
    int(input())
)

mixed_color = (
    (color1[0] + color2[0]) // 2,
    (color1[1] + color2[1]) // 2,
    (color1[2] + color2[2]) // 2
)

print("Mixed RGB:", mixed_color)
