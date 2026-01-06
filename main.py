import time
import subprocess
from PIL import Image
from io import BytesIO

def check_fish():
    x, y = 639, 274

    result = subprocess.check_output([
        "grim",
        "-g", f"{x},{y} 1x1",
        "-"
    ])
    img = Image.open(BytesIO(result))
    r, g, b = img.getpixel((0, 0))
    # print("RGB:", r, g, b)
    #
    # print("HEX:", f"#{r:02x}{g:02x}{b:02x}")

    # Check fish here!!!
    if r == 233 and g == 198 and b == 44:
        return True
    else:
        return False

    # DEBUG
    # half = 25
    # area_x = x - half
    # area_y = y - half
    #
    # if area_x < 0: area_x = 0
    # if area_y < 0: area_y = 0
    #
    # region = subprocess.check_output([
    #     "grim",
    #     "-g", f"{area_x},{area_y} 50x50",
    #     "-"
    # ])
    #
    # region_img = Image.open(BytesIO(region))
    # region_img.save("image.png")
    #
    # print("Saved 50x50 region to image.png")

def right_click():
    subprocess.run(["ydotool", "click", "C1"])

def throw_rod():
    subprocess.run(["ydotool", "click", "41"])
    time.sleep(0.7)
    subprocess.run(["ydotool", "click", "81"])


def main():
    while True:
        if check_fish():
            right_click()
            time.sleep(1)
            throw_rod()
        time.sleep(0.5)

if __name__ == "__main__":
    main()
